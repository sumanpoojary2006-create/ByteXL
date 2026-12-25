"""Verified Clerk sessions mapped to a server-managed review team."""
import json
import os
import re
from functools import lru_cache
from urllib.parse import quote, urlparse

import jwt
import requests
from fastapi import HTTPException, Request


def team():
    try:
        value = json.loads(os.environ['REVIEW_TEAM_JSON'])
        members = [dict(value['manager'], role='reviewer')]
        # Optional extra managers for testing: same powers, never the notification recipient.
        members += [dict(person, role='reviewer') for person in value.get('testManagers', [])]
        members += [dict(person, role='author') for person in value['contentLeads']]
        seen = set()
        for person in members:
            person['email'] = str(person['email']).strip().lower()
            person['name'] = str(person['name']).strip()
            if not person['name'] or not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', person['email']) or person['email'] in seen:
                raise ValueError('Invalid or duplicate team member')
            seen.add(person['email'])
        return members
    except (KeyError, TypeError, ValueError):
        raise HTTPException(503, 'The review team has not been configured. The platform owner must add the manager and content lead emails.')


@lru_cache(maxsize=4)
def jwks_client(issuer):
    return jwt.PyJWKClient(issuer.rstrip('/') + '/.well-known/jwks.json', timeout=10)


def identity(request: Request):
    """Never accept a browser-provided email or role as proof of identity."""
    members = team()
    secret = os.getenv('CLERK_SECRET_KEY', '')
    issuer = os.getenv('CLERK_ISSUER', '').rstrip('/')
    parties = [p.strip() for p in os.getenv('REVIEW_AUTHORIZED_PARTIES', '').split(',') if p.strip()]
    if not secret or not issuer or urlparse(issuer).scheme != 'https' or not parties:
        raise HTTPException(503, 'Email sign-in is awaiting authentication setup.')
    authorization = request.headers.get('authorization', '')
    if not authorization.startswith('Bearer '):
        raise HTTPException(401, 'Sign in with your verified team email.')
    token = authorization[7:]
    try:
        public_key = os.getenv('CLERK_JWT_KEY') or jwks_client(issuer).get_signing_key_from_jwt(token).key
        claims = jwt.decode(token, public_key, algorithms=['RS256'], issuer=issuer,
                            options={'require': ['exp', 'iat', 'nbf', 'iss', 'sub', 'sid'], 'verify_aud': False}, leeway=5)
        if claims.get('azp') not in parties or claims.get('sts', 'active') != 'active':
            raise ValueError('Inactive or invalid origin')
        subject = claims['sub']
        if not re.fullmatch(r'user_[A-Za-z0-9]+', subject):
            raise ValueError('Invalid user')
    except (jwt.PyJWTError, ValueError):
        raise HTTPException(401, 'Your session has expired or is invalid. Sign in again.')
    try:
        response = requests.get('https://api.clerk.com/v1/users/' + quote(subject, safe=''),
                                headers={'Authorization': 'Bearer ' + secret}, timeout=10)
        response.raise_for_status()
        profile = response.json()
        if profile.get('banned') or profile.get('locked'):
            raise HTTPException(403, 'This account does not have review access.')
        # Only the verified primary email can select a role; secondary addresses
        # must not accidentally grant a different staff member's permissions.
        primary = profile.get('primary_email_address_id')
        email = next((e['email_address'].strip().lower() for e in profile.get('email_addresses', [])
                      if e.get('id') == primary and e.get('verification', {}).get('status') == 'verified'), None)
    except (requests.RequestException, ValueError, KeyError):
        raise HTTPException(503, 'Email verification is temporarily unavailable. Try again shortly.')
    person = next((p for p in members if p['email'] == email), None)
    if person is None:
        raise HTTPException(403, 'This verified email is not on the review team. Contact the platform owner.')
    return dict(person, id=subject)


def public_config():
    return {
        'provider': 'clerk',
        'publishableKey': os.getenv('CLERK_PUBLISHABLE_KEY', ''),
        'issuer': os.getenv('CLERK_ISSUER', '').rstrip('/'),
        'ready': bool(os.getenv('CLERK_PUBLISHABLE_KEY') and os.getenv('CLERK_ISSUER')
                      and os.getenv('CLERK_SECRET_KEY') and os.getenv('REVIEW_TEAM_JSON')
                      and os.getenv('REVIEW_AUTHORIZED_PARTIES')),
    }
