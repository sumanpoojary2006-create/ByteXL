## Checking every rule after every change

The library's reviews API has a handful of rules: anyone may read reviews, only signed-in readers may post one, the reviewer is always the signed-in user, ratings must be between 1 and 5, and only a review's author may change or delete it. Today they all work. Next month someone refactors the views, and the owner-only rule quietly disappears. Nobody notices until a reader deletes someone else's review in production.

As an API grows, each change risks breaking something that used to work, and checking everything by hand quickly becomes impossible. Automated tests run your checks in seconds, every time, so you notice problems immediately. They also make it safe to keep improving the code.

![Tests catch broken behaviour each time the code changes](images/u10-02-tests-as-safety-net.png)

> Tests catch broken behaviour each time the code changes

Clicking through the app, or running requests in Postman, catches such problems only if someone remembers to check. Automated tests check every rule, in seconds, every time you run them. Django has a test framework built in, and Django REST Framework adds `APITestCase` and `APIClient` for testing APIs. Tests live in the code, next to what they test, and run with one command: `python manage.py test`.

The examples test the library's reviews API at `/api/reviews/`. Its `Review` model has a book, a reviewer (a user), a rating and a comment. The viewset allows anyone to read, requires authentication to write, saves the signed-in user as the reviewer, and uses a custom permission so only the reviewer may change or delete a review. The serializer rejects ratings outside 1 to 5.

## How Django runs tests

`python manage.py test` finds test files (by default, modules whose names start with `test` inside each app, such as `catalogue/tests.py`), creates a brand-new, empty test database, runs every test method in every test class, and deletes the database afterwards. Your development database and its data are never touched.

Each test method runs inside a transaction that is rolled back when it finishes, so tests cannot affect each other: a book created in one test does not exist in the next. Data that every test needs is created in `setUp`, which runs before each test method.

## Writing API tests with APITestCase

A test class inherits from `APITestCase`. Each method whose name starts with `test_` is one test. Inside, `self.client` is an `APIClient` that sends requests to the project without a running server, and assertion methods such as `assertEqual` check the results. If an assertion fails, the test fails with a message showing the expected and actual values.

![An API test prepares data, calls the endpoint and checks the response](images/u10-02-arrange-act-assert.png)

> An API test prepares data, calls the endpoint and checks the response

<!-- widget: fsd-10-02-00 -->
<iframe title="Writing API tests with APITestCase" width="100%" height="676" style="border:0;width:100%;height:676px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
html.fx .card{height:100%;display:flex;flex-direction:column}
html.fx #v1:not(.hide),html.fx #v2:not(.hide){flex:1;display:flex;flex-direction:column;min-height:0}
html.fx .main{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(250px,1fr);grid-template-rows:minmax(0,1fr);overflow:hidden}
html.fx .left{min-height:0;height:100%;display:flex;flex-direction:column;gap:10px}
html.fx .code{max-height:none;min-height:0;flex:0 1 auto;height:auto}
html.fx .side{min-height:0;height:100%}
html.fx #pm{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pm .vars{flex:1 1 auto;max-height:none;min-height:0}
html.fx.st .code{flex:1 1 auto}
html.fx #pt{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
html.fx #pt .term{flex:1 1 auto;max-height:none;min-height:34px}
@media(max-width:700px){html.fx .main{grid-template-columns:minmax(0,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)}}
html.fx .say{overflow:auto;flex:none}
html.fx #ed{flex:1;height:auto;min-height:100px}
html.fx #v2 .panel{flex:none}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:10px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;background:#fff}
.top{display:flex;align-items:center;gap:8px;padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3}
.top b{font-size:15px}.top .sp{flex:1}
.tab{border:1px solid #2a78d6;background:#fff;color:#2a78d6;border-radius:999px;padding:3px 12px;font:inherit;font-size:13px;cursor:pointer}
.tab.on{background:#2a78d6;color:#fff}
.main{display:flex;gap:10px;padding:10px;flex-wrap:wrap}
.left{flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:10px}
.code{flex:0 1 auto;min-width:0;background:#f7fafd;border:1px solid #dbe8f6;border-radius:10px;padding:6px 0;font:13.5px/1.55 Consolas,&quot;SFMono-Regular&quot;,Menlo,monospace;overflow:auto;max-height:420px}
.ln{display:flex;white-space:pre;padding:0 10px;border-left:4px solid transparent}
.ln i{color:#8aa3bd;font-style:normal;width:26px;flex:none;user-select:none}
.ln.on{background:#d9eaff;border-left-color:#2a78d6}
.side{flex:1 1 250px;display:flex;flex-direction:column;gap:10px;min-width:0}
.panel{border:1px solid #dbe8f6;border-radius:10px;overflow:hidden}
.panel h4{margin:0;padding:4px 10px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
.vars{max-height:260px;overflow:auto;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px}
.v{display:flex;gap:8px;padding:1px 0;flex-wrap:wrap}.v .n{color:#17324d;font-weight:700}.v .r{color:#2a5d94;word-break:break-all}
.v.new .r,.v.chg .r{background:#fff3b0;border-radius:4px;padding:0 4px}
.tag{font:11px Calibri,sans-serif;background:#e0f5e9;color:#1c6b3a;border-radius:999px;padding:0 7px;align-self:center}
.term{background:#10223a;color:#d8e8fa;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;min-height:34px;max-height:150px;overflow:auto;white-space:pre-wrap}
.term .last{color:#7ee0a0}.term .err{color:#ff9a9a}
.say{margin:0 10px 10px;border:1px solid #cfe0f3;border-radius:10px;background:#fff;padding:10px 12px}
.say h3{margin:0 0 4px;font-size:16px}
.say p{margin:4px 0}
.pic{margin-top:8px;border-left:4px solid #f2b84b;background:#fff8e6;padding:6px 10px;border-radius:0 8px 8px 0}
.pic b{color:#9a6200}
.chg{margin-top:6px;font-size:13px;color:#2a5d94}
.ask{margin-top:8px;background:#f1f7ff;border:1px dashed #2a78d6;border-radius:8px;padding:8px 10px}
.opts{display:flex;gap:8px;flex-wrap:wrap}.ask button{flex:1 1 180px;text-align:left;margin:4px 0;padding:6px 10px;border:1px solid #b9d3f0;background:#fff;border-radius:8px;font:inherit;cursor:pointer}
.bar{display:flex;align-items:center;gap:8px;padding:8px 12px;border-top:1px solid #cfe0f3;background:#f7fafd}
.bar button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:5px 16px;cursor:pointer}
.bar button.sec{background:#fff;color:#2a78d6}.bar button:disabled{opacity:.4;cursor:default}
.dots{flex:1;display:flex;gap:3px;flex-wrap:wrap;justify-content:center}
.dots span{width:9px;height:9px;border-radius:50%;background:#cfe0f3;cursor:pointer}.dots span.on{background:#2a78d6}.dots span.past{background:#8fb8ea}
textarea{width:calc(100% - 20px);margin:10px;height:230px;font:13.5px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:8px}
.hide{display:none}
</style></head><body>
<div class=&quot;card&quot; id=&quot;root&quot;>
 <div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><button class=&quot;tab on&quot; id=&quot;t1&quot;>Step through</button><button class=&quot;tab&quot; id=&quot;t2&quot;>Edit and run</button></div>
 <div id=&quot;v1&quot;>
  <div id=&quot;note&quot; style=&quot;padding:6px 12px 0;color:#2a5d94;font-size:13px&quot;></div>
  <div class=&quot;main&quot;><div class=&quot;left&quot;><div class=&quot;code&quot; id=&quot;code&quot;></div>
   <div class=&quot;panel&quot; id=&quot;pt&quot;><h4 id=&quot;tt&quot;>Terminal</h4><div class=&quot;term&quot; id=&quot;term&quot;></div></div></div>
   <div class=&quot;side&quot;><div class=&quot;panel&quot; id=&quot;pm&quot;><h4>Memory (names and values)</h4><div class=&quot;vars&quot; id=&quot;vars&quot;></div></div></div></div>
  <div class=&quot;say&quot; id=&quot;say&quot;></div>
  <div class=&quot;bar&quot;><button class=&quot;sec&quot; id=&quot;back&quot;>Back</button><div class=&quot;dots&quot; id=&quot;dots&quot;></div><button id=&quot;next&quot;>Next</button></div>
 </div>
 <div id=&quot;v2&quot; class=&quot;hide&quot;><textarea id=&quot;ed&quot; spellcheck=&quot;false&quot;></textarea>
  <div class=&quot;bar&quot;><button id=&quot;run&quot;>Run</button><button class=&quot;sec&quot; id=&quot;reset&quot;>Reset code</button><span id=&quot;st&quot; style=&quot;font-size:13px;color:#2a5d94&quot;></span></div>
  <div class=&quot;panel&quot; style=&quot;margin:10px&quot;><h4>Terminal</h4><div class=&quot;term&quot; id=&quot;out&quot;></div></div></div>
</div>
<script>
const D={&quot;title&quot;: &quot;Writing API tests with APITestCase&quot;, &quot;code&quot;: &quot;from django.contrib.auth.models import User\nfrom rest_framework import status\nfrom rest_framework.test import APITestCase\n\nfrom .models import Author, Book, Review\n\n\nclass ReviewAPITests(APITestCase):\n    def setUp(self):\n        self.meera = User.objects.create_user(\&quot;meera\&quot;, password=\&quot;Reading-Room-42\&quot;)\n        self.ravi = User.objects.create_user(\&quot;ravi\&quot;, password=\&quot;Stack-Overflow-7\&quot;)\n        author = Author.objects.create(name=\&quot;R. K. Narayan\&quot;)\n        self.book = Book.objects.create(title=\&quot;The Guide\&quot;, author=author, published_year=1958)\n        self.review = Review.objects.create(book=self.book, reviewer=self.meera, rating=4, comment=\&quot;Raju is unforgettable.\&quot;)\n        self.list_url = \&quot;/api/reviews/\&quot;\n        self.detail_url = f\&quot;/api/reviews/{self.review.id}/\&quot;\n\n    def test_anyone_can_list_reviews(self):\n        response = self.client.get(self.list_url)\n        self.assertEqual(response.status_code, status.HTTP_200_OK)\n        self.assertEqual(len(response.data), 1)\n        self.assertEqual(response.data[0][\&quot;reviewer\&quot;], \&quot;meera\&quot;)\n\n    def test_anonymous_user_cannot_post(self):\n        response = self.client.post(self.list_url, {\&quot;book\&quot;: self.book.id, \&quot;rating\&quot;: 5}, format=\&quot;json\&quot;)\n        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)\n        self.assertEqual(Review.objects.count(), 1)\n\n    def test_signed_in_user_posts_as_themselves(self):\n        self.client.force_authenticate(user=self.ravi)\n        data = {\&quot;book\&quot;: self.book.id, \&quot;rating\&quot;: 5, \&quot;comment\&quot;: \&quot;Classic.\&quot;, \&quot;reviewer\&quot;: self.meera.id}\n        response = self.client.post(self.list_url, data, format=\&quot;json\&quot;)\n        self.assertEqual(response.status_code, status.HTTP_201_CREATED)\n        self.assertEqual(response.data[\&quot;reviewer\&quot;], \&quot;ravi\&quot;)\n        self.assertEqual(Review.objects.get(pk=response.data[\&quot;id\&quot;]).reviewer, self.ravi)\n\n    def test_rating_must_be_between_1_and_5(self):\n        self.client.force_authenticate(user=self.ravi)\n        for bad in [0, 6]:\n            response = self.client.post(self.list_url, {\&quot;book\&quot;: self.book.id, \&quot;rating\&quot;: bad}, format=\&quot;json\&quot;)\n            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)\n            self.assertIn(\&quot;rating\&quot;, response.data)\n\n    def test_only_reviewer_can_edit(self):\n        self.client.force_authenticate(user=self.ravi)\n        response = self.client.patch(self.detail_url, {\&quot;rating\&quot;: 1}, format=\&quot;json\&quot;)\n        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)\n        self.review.refresh_from_db()\n        self.assertEqual(self.review.rating, 4)\n\n    def test_reviewer_can_delete_own_review(self):\n        self.client.force_authenticate(user=self.meera)\n        response = self.client.delete(self.detail_url)\n        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)\n        self.assertFalse(Review.objects.filter(pk=self.review.id).exists())\n\n    def test_token_login_returns_a_token(self):\n        response = self.client.post(\&quot;/api/token/\&quot;, {\&quot;username\&quot;: \&quot;meera\&quot;, \&quot;password\&quot;: \&quot;Reading-Room-42\&quot;}, format=\&quot;json\&quot;)\n        self.assertEqual(response.status_code, status.HTTP_200_OK)\n        self.assertEqual(len(response.data[\&quot;token\&quot;]), 40)&quot;, &quot;steps&quot;: [{&quot;line&quot;: 1, &quot;end&quot;: 1, &quot;title&quot;: &quot;Import from django.contrib.auth.models&quot;, &quot;say&quot;: &quot;Brings in <code>User<\/code> from <code>django.contrib.auth.models<\/code> so the file can use it by name.&quot;, &quot;terms&quot;: [[&quot;User&quot;, &quot;Django's built-in user model&quot;]]}, {&quot;line&quot;: 2, &quot;end&quot;: 2, &quot;title&quot;: &quot;Import from rest_framework&quot;, &quot;say&quot;: &quot;Brings in <code>status<\/code> from <code>rest_framework<\/code> so the file can use it by name.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 3, &quot;end&quot;: 3, &quot;title&quot;: &quot;Import from rest_framework.test&quot;, &quot;say&quot;: &quot;Brings in <code>APITestCase<\/code> from <code>rest_framework.test<\/code> so the file can use it by name.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 5, &quot;end&quot;: 5, &quot;title&quot;: &quot;Import from .models&quot;, &quot;say&quot;: &quot;Brings in <code>Author, Book, Review<\/code> from <code>.models<\/code> so the file can use it by name.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 8, &quot;end&quot;: 8, &quot;title&quot;: &quot;Class ReviewAPITests&quot;, &quot;say&quot;: &quot;Defines <code>ReviewAPITests<\/code>, built on <code>APITestCase<\/code>. It is a group of tests.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 9, &quot;end&quot;: 9, &quot;title&quot;: &quot;Method setUp&quot;, &quot;say&quot;: &quot;<code>setUp<\/code> runs before each test to prepare data.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 10, &quot;end&quot;: 10, &quot;title&quot;: &quot;Store self.meera&quot;, &quot;say&quot;: &quot;Works out <code>User.objects.create_user('meera', password='Reading-Room-42')<\/code> and stores the result in <code>self.meera<\/code>.&quot;, &quot;terms&quot;: [[&quot;User&quot;, &quot;Django's built-in user model&quot;], [&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;]]}, {&quot;line&quot;: 11, &quot;end&quot;: 11, &quot;title&quot;: &quot;Store self.ravi&quot;, &quot;say&quot;: &quot;Works out <code>User.objects.create_user('ravi', password='Stack-Overflow-7')<\/code> and stores the result in <code>self.ravi<\/code>.&quot;, &quot;terms&quot;: [[&quot;User&quot;, &quot;Django's built-in user model&quot;], [&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;]]}, {&quot;line&quot;: 12, &quot;end&quot;: 12, &quot;title&quot;: &quot;Store author&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>author<\/code>. A database query built as a chain. <code>create(name='R. K. Narayan')<\/code>: builds an object and saves it in one step.&quot;, &quot;terms&quot;: [[&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;], [&quot;create&quot;, &quot;builds an object and saves it in one step&quot;], [&quot;name&quot;, &quot;a label for the route, so templates can link to it without typing the address&quot;]]}, {&quot;line&quot;: 13, &quot;end&quot;: 13, &quot;title&quot;: &quot;Store self.book&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>self.book<\/code>. A database query built as a chain. <code>create(title='The Guide', author=author, published_year=1958)<\/code>: builds an object and saves it in one step.&quot;, &quot;terms&quot;: [[&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;], [&quot;create&quot;, &quot;builds an object and saves it in one step&quot;]]}, {&quot;line&quot;: 14, &quot;end&quot;: 14, &quot;title&quot;: &quot;Store self.review&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>self.review<\/code>. A database query built as a chain. <code>create(book=self.book, reviewer=self.meera, rating=4, comment='Raju is unforgettable.')<\/code>: builds an object and saves it in one step.&quot;, &quot;terms&quot;: [[&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;], [&quot;create&quot;, &quot;builds an object and saves it in one step&quot;]]}, {&quot;line&quot;: 15, &quot;end&quot;: 15, &quot;title&quot;: &quot;Set self.list_url&quot;, &quot;say&quot;: &quot;Stores <code>'/api/reviews/'<\/code> in <code>self.list_url<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 16, &quot;end&quot;: 16, &quot;title&quot;: &quot;Store self.detail_url&quot;, &quot;say&quot;: &quot;Works out <code>f'/api/reviews/{self.review.id}/'<\/code> and stores the result in <code>self.detail_url<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 18, &quot;end&quot;: 18, &quot;title&quot;: &quot;Method test_anyone_can_list_reviews&quot;, &quot;say&quot;: &quot;<code>test_anyone_can_list_reviews<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 19, &quot;end&quot;: 19, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>GET<\/b> request to <code>self.list_url<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 20, &quot;end&quot;: 20, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_200_OK)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 21, &quot;end&quot;: 21, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(len(response.data), 1)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 22, &quot;end&quot;: 22, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.data[0]['reviewer'], 'meera')<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 24, &quot;end&quot;: 24, &quot;title&quot;: &quot;Method test_anonymous_user_cannot_post&quot;, &quot;say&quot;: &quot;<code>test_anonymous_user_cannot_post<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 25, &quot;end&quot;: 25, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>POST<\/b> request to <code>self.list_url<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 26, &quot;end&quot;: 26, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 27, &quot;end&quot;: 27, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(Review.objects.count(), 1)<\/code>.&quot;, &quot;terms&quot;: [[&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;], [&quot;count&quot;, &quot;how many rows match&quot;]]}, {&quot;line&quot;: 29, &quot;end&quot;: 29, &quot;title&quot;: &quot;Method test_signed_in_user_posts_as_themselves&quot;, &quot;say&quot;: &quot;<code>test_signed_in_user_posts_as_themselves<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 30, &quot;end&quot;: 30, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.client.force_authenticate(user=self.ravi)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 31, &quot;end&quot;: 31, &quot;title&quot;: &quot;Set data&quot;, &quot;say&quot;: &quot;<code>data<\/code> is a dictionary of settings with 4 entries.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 32, &quot;end&quot;: 32, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>POST<\/b> request to <code>self.list_url<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 33, &quot;end&quot;: 33, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_201_CREATED)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 34, &quot;end&quot;: 34, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.data['reviewer'], 'ravi')<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 35, &quot;end&quot;: 35, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(Review.objects.get(pk=response.data['id']).reviewe...<\/code>.&quot;, &quot;terms&quot;: [[&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;], [&quot;get&quot;, &quot;exactly one row; raises an error if there are none or several&quot;]]}, {&quot;line&quot;: 37, &quot;end&quot;: 37, &quot;title&quot;: &quot;Method test_rating_must_be_between_1_and_5&quot;, &quot;say&quot;: &quot;<code>test_rating_must_be_between_1_and_5<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 38, &quot;end&quot;: 38, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.client.force_authenticate(user=self.ravi)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 39, &quot;end&quot;: 39, &quot;title&quot;: &quot;Loop&quot;, &quot;say&quot;: &quot;Goes through <code>[0, 6]<\/code> one value at a time, storing each in <code>bad<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 40, &quot;end&quot;: 40, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>POST<\/b> request to <code>self.list_url<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 41, &quot;end&quot;: 41, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 42, &quot;end&quot;: 42, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertIn('rating', response.data)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 44, &quot;end&quot;: 44, &quot;title&quot;: &quot;Method test_only_reviewer_can_edit&quot;, &quot;say&quot;: &quot;<code>test_only_reviewer_can_edit<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 45, &quot;end&quot;: 45, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.client.force_authenticate(user=self.ravi)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 46, &quot;end&quot;: 46, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>PATCH<\/b> request to <code>self.detail_url<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 47, &quot;end&quot;: 47, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 48, &quot;end&quot;: 48, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.review.refresh_from_db()<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 49, &quot;end&quot;: 49, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(self.review.rating, 4)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 51, &quot;end&quot;: 51, &quot;title&quot;: &quot;Method test_reviewer_can_delete_own_review&quot;, &quot;say&quot;: &quot;<code>test_reviewer_can_delete_own_review<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 52, &quot;end&quot;: 52, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.client.force_authenticate(user=self.meera)<\/code>.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 53, &quot;end&quot;: 53, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>DELETE<\/b> request to <code>self.detail_url<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 54, &quot;end&quot;: 54, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 55, &quot;end&quot;: 55, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertFalse(Review.objects.filter(pk=self.review.id).exists())<\/code>.&quot;, &quot;terms&quot;: [[&quot;objects&quot;, &quot;the manager: the door through which you query a model's table&quot;], [&quot;filter&quot;, &quot;only the rows that match the conditions&quot;], [&quot;exists&quot;, &quot;True if at least one row matches&quot;]]}, {&quot;line&quot;: 57, &quot;end&quot;: 57, &quot;title&quot;: &quot;Method test_token_login_returns_a_token&quot;, &quot;say&quot;: &quot;<code>test_token_login_returns_a_token<\/code> is one test.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 58, &quot;end&quot;: 58, &quot;title&quot;: &quot;Store response&quot;, &quot;say&quot;: &quot;Runs the line and stores the result in <code>response<\/code>. Sends a <b>POST<\/b> request to <code>'/api/token/'<\/code> the way a browser or app would, but from test code, and returns the response.&quot;, &quot;terms&quot;: []}, {&quot;line&quot;: 59, &quot;end&quot;: 59, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(response.status_code, status.HTTP_200_OK)<\/code>.&quot;, &quot;terms&quot;: [[&quot;status&quot;, &quot;named HTTP status codes such as HTTP_201_CREATED&quot;]]}, {&quot;line&quot;: 60, &quot;end&quot;: 60, &quot;title&quot;: &quot;Run a call&quot;, &quot;say&quot;: &quot;Runs <code>self.assertEqual(len(response.data['token']), 40)<\/code>.&quot;, &quot;terms&quot;: []}], &quot;static&quot;: true, &quot;output&quot;: &quot;&quot;, &quot;hm&quot;: 440, &quot;hs&quot;: 100, &quot;H&quot;: 676};
const $=i=>document.getElementById(i);
const esc=s=>s.replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;D.steps.forEach(s=>{delete s.ask});
if(D.static){$(&quot;pm&quot;).querySelector(&quot;h4&quot;).textContent=&quot;Words in this line&quot;;$(&quot;t2&quot;).textContent=&quot;Copy code&quot;;}if(D.note)$(&quot;note&quot;).innerHTML=D.note;
const L=D.code.split(&quot;\n&quot;); if(L[L.length-1]===&quot;&quot;)L.pop();
let i=0,answered={};
if(D.static)document.documentElement.classList.add(&quot;st&quot;);
const FX=!!D.H&amp;&amp;location.hash!==&quot;#m&quot;;if(FX){document.documentElement.classList.add(&quot;fx&quot;);if(D.hm)$(&quot;v1&quot;).querySelector(&quot;.main&quot;).style.minHeight=D.hm+&quot;px&quot;;if(D.hs)$(&quot;say&quot;).style.minHeight=D.hs+&quot;px&quot;;}
function fit(){if(FX)return;try{const f=window.frameElement;if(f){f.style.height=(document.documentElement.scrollHeight+4)+&quot;px&quot;;f.height=f.style.height}}catch(e){}}
function renderStatic(){
 const s=D.steps[i];
 $(&quot;code&quot;).innerHTML=L.map((x,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(x)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 $(&quot;vars&quot;).innerHTML=s.terms&amp;&amp;s.terms.length?s.terms.map(w=>`<div style=&quot;padding:2px 0&quot;><b>${esc(w[0])}</b><div style=&quot;font:13px Calibri,sans-serif;color:#2a5d94&quot;>${esc(w[1])}</div></div>`).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing new here</span>';
 const last=i===D.steps.length-1;
 $(&quot;pt&quot;).style.display=(last&amp;&amp;D.output)?&quot;&quot;:&quot;none&quot;;if(last&amp;&amp;D.output){$(&quot;tt&quot;).textContent=&quot;What running it shows&quot;;$(&quot;term&quot;).textContent=D.output}
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}`;
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>go(+d.dataset.k));
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1;$(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;fit();
}
function render(){
 if(D.static)return renderStatic();
 const s=D.steps[i],p=i>0?D.steps[i-1]:null;
 $(&quot;code&quot;).innerHTML=L.map((t,k)=>{const n=k+1,on=n>=s.line&amp;&amp;n<=s.end;return `<div class=&quot;ln${on?&quot; on&quot;:&quot;&quot;}&quot;><i>${n}</i>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;);
 {const c=$(&quot;code&quot;),o=c.querySelector(&quot;.ln.on&quot;);if(o){const cr=c.getBoundingClientRect(),or=o.getBoundingClientRect();if(or.top<cr.top+8||or.bottom>cr.bottom-8)c.scrollTop+=or.top-cr.top-c.clientHeight/3}}
 const a=s.ask,hold=a&amp;&amp;answered[i]===undefined;
 const base=x=>x>0?D.steps[x-1]:{vars:D.pre||[],out:&quot;&quot;};
 const V=hold?base(i).vars:s.vars, O=hold?base(i).out:s.out, pb=hold?base(Math.max(i-1,0)):base(i);
 const before=Object.fromEntries(pb.vars.map(v=>[v[0]+&quot;|&quot;+(v[3]||&quot;&quot;),v[1]]));
 const grp={};V.forEach(v=>{if(v[2])(grp[v[2]]=grp[v[2]]||[]).push(v[0])});
 let lastScope=&quot;&quot;;$(&quot;vars&quot;).innerHTML=V.length?V.map(v=>{const hd=(v[3]&amp;&amp;v[3]!==lastScope)?`<div style=&quot;margin-top:4px;font:700 11px Calibri,sans-serif;color:#9a6200;text-transform:uppercase&quot;>Inside ${v[3]}</div>`:&quot;&quot;;lastScope=v[3]||&quot;&quot;;const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);const c=!(kk in before)?&quot;new&quot;:(before[kk]!==v[1]?&quot;chg&quot;:&quot;&quot;);const sh=v[2]&amp;&amp;grp[v[2]].length>1?`<span class=&quot;tag&quot;>same object as ${grp[v[2]].filter(x=>x!==v[0]).join(&quot;, &quot;)}</span>`:&quot;&quot;;return hd+`<div class=&quot;v ${c}&quot;><span class=&quot;n&quot;>${esc(v[0])}</span><span class=&quot;r&quot;>${esc(v[1])}</span>${sh}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#8aa3bd&quot;>nothing stored yet</span>';
 const lines=O.split(&quot;\n&quot;);if(lines[lines.length-1]===&quot;&quot;)lines.pop();
 const po=pb.out;const poLines=po?po.split(&quot;\n&quot;).length-1:0;
 $(&quot;term&quot;).innerHTML=lines.length?lines.map((t,k)=>{const isErr=s.error&amp;&amp;!hold&amp;&amp;k>=poLines;return `<div class=&quot;${isErr?&quot;err&quot;:(k>=poLines?&quot;last&quot;:&quot;&quot;)}&quot;>${esc(t)||&quot; &quot;}</div>`}).join(&quot;&quot;):'<span style=&quot;color:#6f87a3&quot;>(empty)</span>';
 $(&quot;term&quot;).scrollTop=$(&quot;term&quot;).scrollHeight;
 const ch=hold?[]:V.filter(v=>{const kk=v[0]+&quot;|&quot;+(v[3]||&quot;&quot;);return !(kk in before)||before[kk]!==v[1]}).map(v=>`<code>${esc(v[0])}</code> is now <code>${esc(v[1])}</code>`);
let askHtml=&quot;&quot;;
 if(a&amp;&amp;answered[i]===undefined)askHtml=`<div class=&quot;ask&quot;><b>Think first:</b> ${esc(a.q)}<div class=&quot;opts&quot;>${a.opts.map((o,k)=>`<button data-k=&quot;${k}&quot;>${esc(o)}</button>`).join(&quot;&quot;)}</div></div>`;
 else if(a)askHtml=`<div class=&quot;ask&quot;><b>${answered[i]===a.ans?&quot;Right.&quot;:&quot;Not quite.&quot;}</b> ${esc(a.why)}</div>`;
 $(&quot;say&quot;).innerHTML=`<h3>${esc(s.title)}</h3><p>${s.say}</p>${s.pic?`<div class=&quot;pic&quot;><b>In real life:</b> ${s.pic}</div>`:&quot;&quot;}${ch.length?`<div class=&quot;chg&quot;>What changed: ${ch.join(&quot;; &quot;)}</div>`:&quot;&quot;}${askHtml}`;
 $(&quot;say&quot;).querySelectorAll(&quot;.ask button&quot;).forEach(b=>b.onclick=()=>{answered[i]=+b.dataset.k;render()});
 $(&quot;dots&quot;).innerHTML=D.steps.map((_,k)=>`<span class=&quot;${k===i?&quot;on&quot;:k<i?&quot;past&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;></span>`).join(&quot;&quot;);
 $(&quot;dots&quot;).querySelectorAll(&quot;span&quot;).forEach(d=>d.onclick=()=>{const k=+d.dataset.k;if(k<=reach())go(k)});
 $(&quot;back&quot;).disabled=i===0;$(&quot;next&quot;).disabled=i===D.steps.length-1||(a&amp;&amp;answered[i]===undefined);
 $(&quot;next&quot;).textContent=i===D.steps.length-1?&quot;End&quot;:&quot;Next&quot;;
 fit();
}
function reach(){let r=0;while(r<D.steps.length-1&amp;&amp;(!D.steps[r].ask||answered[r]!==undefined))r++;return r}
function go(k){i=k;render()}
$(&quot;next&quot;).onclick=()=>{if(i<D.steps.length-1)go(i+1)};$(&quot;back&quot;).onclick=()=>{if(i>0)go(i-1)};
document.addEventListener(&quot;keydown&quot;,e=>{if($(&quot;v1&quot;).classList.contains(&quot;hide&quot;))return;if(e.key===&quot;ArrowRight&quot;)$(&quot;next&quot;).click();if(e.key===&quot;ArrowLeft&quot;)$(&quot;back&quot;).click()});
$(&quot;t1&quot;).onclick=()=>{$(&quot;v1&quot;).classList.remove(&quot;hide&quot;);$(&quot;v2&quot;).classList.add(&quot;hide&quot;);$(&quot;t1&quot;).classList.add(&quot;on&quot;);$(&quot;t2&quot;).classList.remove(&quot;on&quot;);fit()};
$(&quot;t2&quot;).onclick=()=>{if(D.static){const ta=document.createElement(&quot;textarea&quot;);ta.value=D.code;document.body.appendChild(ta);ta.select();try{document.execCommand(&quot;copy&quot;)}catch(e){}ta.remove();$(&quot;t2&quot;).textContent=&quot;Copied&quot;;setTimeout(()=>$(&quot;t2&quot;).textContent=&quot;Copy code&quot;,1500);return}$(&quot;v2&quot;).classList.remove(&quot;hide&quot;);$(&quot;v1&quot;).classList.add(&quot;hide&quot;);$(&quot;t2&quot;).classList.add(&quot;on&quot;);$(&quot;t1&quot;).classList.remove(&quot;on&quot;);fit()};
const EC=(D.setup?D.setup+&quot;\n\n# ---- the lesson code starts here ----\n&quot;:&quot;&quot;)+D.code;
$(&quot;ed&quot;).value=EC;
$(&quot;reset&quot;).onclick=()=>{$(&quot;ed&quot;).value=EC};
let py=null;
$(&quot;run&quot;).onclick=async()=>{
 const st=$(&quot;st&quot;);$(&quot;run&quot;).disabled=true;
 try{
  if(!py){st.textContent=&quot;Loading Python (first run only)...&quot;;await new Promise((ok,no)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=ok;s.onerror=()=>no(new Error(&quot;Could not load Python. Check the internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide()}
  st.textContent=&quot;Running...&quot;;
  py.globals.set(&quot;USER_CODE&quot;,$(&quot;ed&quot;).value);
  const r=await py.runPythonAsync(&quot;import io,sys\n_b=io.StringIO();_o=sys.stdout;sys.stdout=_b\ntry:\n    exec(compile(USER_CODE,'<s>','exec'),{'__name__':'__main__'})\nexcept Exception as e:\n    print('Traceback (most recent call last):\\n  ...\\n'+type(e).__name__+': '+str(e))\nfinally:\n    sys.stdout=_o\n_b.getvalue()&quot;);
  $(&quot;out&quot;).textContent=r||&quot;(no output)&quot;;st.textContent=&quot;Done.&quot;;
 }catch(e){$(&quot;out&quot;).textContent=String(e.message||e);st.textContent=&quot;&quot;}
 $(&quot;run&quot;).disabled=false;fit();
};
render();
</script>
<script>
window.measure=function(){
 const mn=document.querySelector(&quot;.main&quot;),sy=$(&quot;say&quot;);let hm=0,hs=0;const m=()=>{hm=Math.max(hm,mn.offsetHeight);hs=Math.max(hs,sy.offsetHeight)};
 for(let k=0;k<D.steps.length;k++){go(k);m();const a=document.querySelectorAll(&quot;.ask button&quot;);if(a.length){a[0].click();m()}}
 mn.style.minHeight=hm+&quot;px&quot;;sy.style.minHeight=hs+&quot;px&quot;;go(0);
 let H=document.body.offsetHeight;
 $(&quot;t2&quot;).click();if(!D.static)H=Math.max(H,document.body.offsetHeight);$(&quot;t1&quot;).click();
 return {hm,hs,H:H+2};
};
</script></body></html>
"></iframe>

Every test follows the same three-part shape, sometimes called arrange, act, assert: set up the situation (a user signed in, some data present), make one request, and check both the response and the database. Checking the database matters as much as checking the status code. A test that only checked for 403 would miss a bug where the API refused the request but had already saved the change.

`force_authenticate(user=...)` tells the test client to treat requests as coming from that user, without going through the token endpoint. It keeps tests about permissions short. The last test exercises the real token endpoint, so the login itself is covered too.

The test names describe the rule being checked, so when a test fails, its name alone says what broke.

## Running the tests

```bash norun
python manage.py test catalogue -v 2 2>&1 | grep -E '^(test_|Ran|OK|FAILED|Found)' | sed -E 's/ \(catalogue\.tests\.ReviewAPITests\.[a-z_0-9]+\)//; s/Ran ([0-9]+) tests in [0-9.]+s/Ran \1 tests/'
```

```text
Found 7 test(s).
test_anonymous_user_cannot_post ... ok
test_anyone_can_list_reviews ... ok
test_only_reviewer_can_edit ... ok
test_rating_must_be_between_1_and_5 ... ok
test_reviewer_can_delete_own_review ... ok
test_signed_in_user_posts_as_themselves ... ok
test_token_login_returns_a_token ... ok
Ran 7 tests
OK
```

`-v 2` lists each test by name. All seven passed. The time each run takes depends on the computer and is removed from the output above.

## What a failing test looks like

Suppose a teammate edits the viewset and, by accident, drops the custom permission class, leaving only "authenticated users may write":

```bash norun
python manage.py test catalogue 2>&1 | grep -E '^(FAIL:|AssertionError|Ran|FAILED)' | sed -E 's/Ran ([0-9]+) tests in [0-9.]+s/Ran \1 tests/'
```

```text
FAIL: test_only_reviewer_can_edit (catalogue.tests.ReviewAPITests.test_only_reviewer_can_edit)
AssertionError: 200 != 403
Ran 7 tests
FAILED (failures=1)
```

The failure names the broken rule, `test_only_reviewer_can_edit`, and shows that the API returned 200 where 403 was expected. Without the test, the first person to notice might have been a reader whose review was changed by someone else.

## What to test

You cannot test everything, and you do not need to. Concentrate on the rules that matter and the places where bugs are expensive:

![Each endpoint is tested for signed-out users, owners and other users](images/u10-02-test-matrix.png)

> Each endpoint is tested for signed-out users, owners and other users

| Test | Example |
|---|---|
| Each permission rule, both allowed and refused | Anonymous `POST` gives 401; non-owner `PATCH` gives 403; owner `DELETE` gives 204 |
| Each validation rule, at its boundaries | Ratings 0 and 6 rejected; 1 and 5 accepted |
| Data the server sets, not the client | The reviewer is the signed-in user, whatever the request says |
| The shape of responses that clients depend on | List responses contain `reviewer` as a username |
| Bugs once fixed | A test that reproduces the bug, so it cannot quietly return |

Assertions you will use most:

| Assertion | Checks |
|---|---|
| `assertEqual(a, b)` | `a == b` |
| `assertIn(item, container)` | `item in container`, such as a field name in error data |
| `assertTrue(x)`, `assertFalse(x)` | `x` is true or false |
| `assertContains(response, text)` | The response body contains the text (and status 200 by default) |

## Making tests a habit

Run `python manage.py test` before every commit and every push. Many teams go further and have GitHub run the tests automatically on every pull request, using GitHub Actions, so that a pull request that breaks a rule shows a red cross before anyone merges it. A test suite is only useful if it is run, and only trusted if it passes; never commit with failing tests and a promise to fix them later.

## Practice what you learned

Work through the tasks one at a time. Write the code yourself and press Run tests. If you get stuck, open the hint, and the Solutions tab shows one way to write every answer.

<!-- widget: fsd-10-02-revise -->
<iframe title="Practice: Testing Django APIs" width="100%" height="654" style="border:0;width:100%;height:654px;display:block" sandbox="allow-scripts allow-same-origin" srcdoc="<!DOCTYPE html>
<html lang=&quot;en&quot;><head><meta charset=&quot;utf-8&quot;><meta name=&quot;viewport&quot; content=&quot;width=device-width,initial-scale=1&quot;>
<style>
*{box-sizing:border-box}html,body{margin:0}
html.fx,html.fx body{height:100%;overflow:hidden}
body{font:15px/1.5 Calibri,Carlito,&quot;Segoe UI&quot;,system-ui,sans-serif;color:#17324d;background:#fff;padding:8px}
.card{border:1px solid #cfe0f3;border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
html.fx .card{height:100%}
.top{padding:8px 12px;background:#eef5fd;border-bottom:1px solid #cfe0f3;display:flex;gap:10px;align-items:center}
.top b{font-size:15px}.top .sp{flex:1}.top small{color:#2a5d94}
.pills{display:flex;gap:6px;flex-wrap:wrap;padding:8px 12px;border-bottom:1px solid #e3eefa}
.pill{border:1px solid #b9d3f0;background:#fff;border-radius:999px;padding:2px 10px;font-size:13px;cursor:pointer;color:#2a5d94}
.pill.on{background:#2a78d6;color:#fff;border-color:#2a78d6}.pill.ok{border-color:#2d9a58;background:#e0f5e9;color:#1c6b3a}.pill.ok.on{background:#2d9a58;color:#fff}
.body{padding:10px 14px;display:flex;flex-direction:column}
html.fx .body{flex:1;min-height:0;overflow:auto}
h3{margin:0 0 4px;font-size:18px}
.story{color:#3d5a78;margin:0 0 6px}
.ask{background:#eaf3ff;border-left:4px solid #2a78d6;padding:6px 10px;border-radius:0 8px 8px 0;margin:4px 0 6px;font-weight:600}
code{background:#eef5fd;border-radius:4px;padding:0 4px;font:13px Consolas,Menlo,monospace}
.ex{font:12.5px/1.5 Consolas,Menlo,monospace;background:#f7fafd;border:1px solid #dbe8f6;border-radius:8px;padding:5px 9px;margin:0 0 6px;white-space:pre-wrap}
.ex b{font:700 11px Calibri,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#2a5d94;display:block}
textarea{display:block;width:100%;flex:none;overflow:auto;font:13px/1.5 Consolas,Menlo,monospace;border:1px solid #b9d3f0;border-radius:8px;padding:6px 8px;resize:none;background:#fff;tab-size:4}
.fx textarea{flex:1 1 auto;min-height:90px}
.go{display:flex;gap:8px;align-items:center;margin-top:6px;flex:none;flex-wrap:wrap}
.go button{font:inherit;border-radius:8px;border:1px solid #2a78d6;background:#2a78d6;color:#fff;padding:4px 14px;cursor:pointer}
.go button.sec{background:#fff;color:#2a78d6}.go button:disabled{opacity:.5}
.res{flex:none;margin-top:6px;font-size:14px}
html.fx .res{max-height:34%;overflow:auto}
.res .sum{font-weight:700}.res .sum.ok{color:#1c6b3a}.res .sum.no{color:#8a2d2d}
.res table{border-collapse:collapse;width:100%;font:12.5px Consolas,Menlo,monospace;margin-top:3px}
.res td,.res th{border:1px solid #dbe8f6;padding:2px 6px;text-align:left;vertical-align:top;white-space:pre-wrap;word-break:break-word}.res th{background:#eef5fd;font:700 11px Calibri,sans-serif;letter-spacing:.05em;text-transform:uppercase;color:#2a5d94}
.res tr.f td{background:#fdeeee}.res tr.p td{background:#eefaf2}
.sol{flex:none;margin-top:6px;border:1px solid #cfe0f3;border-radius:8px;background:#f7fafd;max-height:300px;overflow:auto}
.sol h5{margin:0;padding:3px 9px;font-size:11px;letter-spacing:.06em;text-transform:uppercase;background:#eef5fd;color:#2a5d94}
pre{margin:0;padding:6px 10px;font:13px/1.5 Consolas,Menlo,monospace;white-space:pre;overflow:auto}
.hint{flex:none;margin-top:6px;background:#fff8e6;border-left:4px solid #f2b84b;padding:4px 10px;border-radius:0 8px 8px 0}
.sols .s{margin-bottom:10px}.sols h4{margin:0 0 3px;font-size:14px}
</style></head><body>
<div class=&quot;card&quot; id=&quot;card&quot;><div class=&quot;top&quot;><b id=&quot;ttl&quot;></b><span class=&quot;sp&quot;></span><small id=&quot;sc&quot;></small></div>
<div class=&quot;pills&quot; id=&quot;pills&quot;></div><div class=&quot;body&quot; id=&quot;body&quot;></div></div>
<script>
const D={&quot;title&quot;: &quot;Practice: Testing Django APIs&quot;, &quot;tasks&quot;: [{&quot;title&quot;: &quot;Assert like a test&quot;, &quot;story&quot;: &quot;A test compares what happened with what should happen.&quot;, &quot;ask&quot;: &quot;Write `run_checks(checks)` where `checks` is a list of `(name, actual, expected)`; return `{'passed': n, 'failed': [names of failing checks]}`.&quot;, &quot;starter&quot;: &quot;def run_checks(checks):\n    pass&quot;, &quot;solution&quot;: &quot;def run_checks(checks):\n    failed = [name for name, actual, expected in checks if actual != expected]\n    return {'passed': len(checks) - len(failed), 'failed': failed}&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;run_checks([('a',1,1),('b',2,3)])&quot;, &quot;expect&quot;: {&quot;passed&quot;: 1, &quot;failed&quot;: [&quot;b&quot;]}}, {&quot;call&quot;: &quot;run_checks([])&quot;, &quot;expect&quot;: {&quot;passed&quot;: 0, &quot;failed&quot;: []}}], &quot;hint&quot;: &quot;Each check is one comparison.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;The rule under test&quot;, &quot;story&quot;: &quot;Anyone may read reviews; only signed-in readers may post; the reviewer is always the signed-in user.&quot;, &quot;ask&quot;: &quot;Write `post_review(user, text)` returning `(401, None)` with no user, `(400, None)` for empty text, else `(201, {'author': user, 'text': text})`.&quot;, &quot;starter&quot;: &quot;def post_review(user, text):\n    pass&quot;, &quot;solution&quot;: &quot;def post_review(user, text):\n    if not user:\n        return (401, None)\n    if not text.strip():\n        return (400, None)\n    return (201, {'author': user, 'text': text})&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;post_review(None,'great')&quot;, &quot;expect&quot;: [401, null]}, {&quot;call&quot;: &quot;post_review('asha','')&quot;, &quot;expect&quot;: [400, null]}, {&quot;call&quot;: &quot;post_review('asha','great')&quot;, &quot;expect&quot;: [201, {&quot;author&quot;: &quot;asha&quot;, &quot;text&quot;: &quot;great&quot;}]}], &quot;hint&quot;: &quot;Order the checks so each failure has its own code.&quot;, &quot;lang&quot;: &quot;python&quot;}, {&quot;title&quot;: &quot;Boundary tests&quot;, &quot;story&quot;: &quot;Bugs hide at the edges: 0, 1 and the limit.&quot;, &quot;ask&quot;: &quot;Write `boundary_values(low, high)` returning the sorted list `[low-1, low, low+1, high-1, high, high+1]` without duplicates.&quot;, &quot;starter&quot;: &quot;def boundary_values(low, high):\n    pass&quot;, &quot;solution&quot;: &quot;def boundary_values(low, high):\n    return sorted({low - 1, low, low + 1, high - 1, high, high + 1})&quot;, &quot;tests&quot;: [{&quot;call&quot;: &quot;boundary_values(1,40)&quot;, &quot;expect&quot;: [0, 1, 2, 39, 40, 41]}, {&quot;call&quot;: &quot;boundary_values(1,2)&quot;, &quot;expect&quot;: [0, 1, 2, 3]}], &quot;hint&quot;: &quot;A set removes duplicates when the range is tiny.&quot;, &quot;lang&quot;: &quot;python&quot;}]};const $=i=>document.getElementById(i);
const esc=s=>String(s).replace(/&amp;/g,&quot;&amp;amp;&quot;).replace(/</g,&quot;&amp;lt;&quot;).replace(/>/g,&quot;&amp;gt;&quot;);
$(&quot;ttl&quot;).textContent=D.title;
let i=0;const N=D.tasks.length,ok={},code={},res={},hint={},showsol={},tries={};
const J=v=>JSON.stringify(v);
let AUTO=false;try{AUTO=!!window.frameElement}catch(e){}
if(!AUTO)document.documentElement.classList.add(&quot;fx&quot;);
function fit(){if(!AUTO)return;try{const f=window.frameElement,h=$(&quot;card&quot;).offsetHeight+18;f.style.height=h+&quot;px&quot;;f.height=h}catch(e){}}
function grow(ta){if(!AUTO)return;ta.style.height=&quot;auto&quot;;ta.style.height=(ta.scrollHeight+2)+&quot;px&quot;}
let py=null;
async function loadPy(){if(py)return py;await new Promise((a,b)=>{const s=document.createElement(&quot;script&quot;);s.src=&quot;https://cdn.jsdelivr.net/pyodide/v0.29.3/full/pyodide.js&quot;;s.onload=a;s.onerror=()=>b(new Error(&quot;Could not load Python. Check your internet connection.&quot;));document.head.appendChild(s)});py=await loadPyodide();return py}
const raises=f=>{try{f()}catch(e){return e&amp;&amp;e.name||'Error'}return null};
async function runTests(t,src){
 if(t.lang===&quot;js&quot;){const out=[];for(const x of t.tests){let got,err=&quot;&quot;;try{got=new Function(&quot;raises&quot;,src+&quot;\nreturn (&quot;+x.call+&quot;);&quot;)(raises)}catch(e){err=String(e&amp;&amp;e.message||e)}
   out.push({call:x.call,exp:J(x.expect),got:err?&quot;&quot;:J(got===undefined?null:got),err,pass:!err&amp;&amp;J(got===undefined?null:got)===J(x.expect)})}return out}
 const p=await loadPy();if(/\bsqlite3\b/.test(src))await p.loadPackage('sqlite3');p.globals.set(&quot;USER_CODE&quot;,src);p.globals.set(&quot;TESTS&quot;,J(t.tests));
 const r=await p.runPythonAsync(`
import json
def raises(f):
    try:
        f()
    except BaseException as e:
        return type(e).__name__
    return None
def _norm(x):
    if isinstance(x,bool): return x
    if isinstance(x,float) and x.is_integer(): return int(x)
    if isinstance(x,(list,tuple)): return [_norm(i) for i in x]
    if isinstance(x,dict): return {str(k):_norm(v) for k,v in x.items()}
    return x
_ns={'__name__':'__main__','raises':raises}
_out=[]
try:
    exec(compile(USER_CODE,'<your code>','exec'),_ns)
    _fail=''
except BaseException as e:
    _fail=type(e).__name__+': '+str(e)
for t in json.loads(TESTS):
    exp=json.dumps(t['expect'],sort_keys=True)
    if _fail:
        _out.append({'call':t['call'],'exp':exp,'got':'','err':_fail,'pass':False});continue
    try:
        got=json.dumps(_norm(eval(t['call'],_ns)),sort_keys=True,default=repr)
        _out.append({'call':t['call'],'exp':exp,'got':got,'err':'','pass':got==exp})
    except BaseException as e:
        _out.append({'call':t['call'],'exp':exp,'got':'','err':type(e).__name__+': '+str(e),'pass':False})
json.dumps(_out)`);
 return JSON.parse(r)}
async function run(btn){
 const t=D.tasks[i],src=$(&quot;ta&quot;).value;code[i]=src;
 if(!src.trim()){res[i]={empty:1};return render()}
 btn.disabled=true;btn.textContent=&quot;Running...&quot;;
 try{const r=await runTests(t,src);res[i]={r};const all=r.every(x=>x.pass);if(all)ok[i]=true;else tries[i]=(tries[i]||0)+1}
 catch(e){res[i]={err:String(e.message||e)}}
 render()}
function resHtml(k){const r=res[k];if(!r)return&quot;&quot;;
 if(r.empty)return`<div class=&quot;res&quot;><div class=&quot;sum no&quot;>Write your code in the box first, then press Run tests.</div></div>`;
 if(r.err)return`<div class=&quot;res&quot;><div class=&quot;sum no&quot;>${esc(r.err)}</div></div>`;
 const p=r.r.filter(x=>x.pass).length,all=p===r.r.length;
 return`<div class=&quot;res&quot;><div class=&quot;sum ${all?&quot;ok&quot;:&quot;no&quot;}&quot;>${all?&quot;All &quot;+r.r.length+&quot; tests passed. Well done.&quot;:p+&quot; of &quot;+r.r.length+&quot; tests passed. Compare your result with the expected one and fix your code.&quot;}</div><table><tr><th>Test</th><th>Expected</th><th>Your result</th></tr>${r.r.map(x=>`<tr class=&quot;${x.pass?&quot;p&quot;:&quot;f&quot;}&quot;><td>${esc(x.call)}</td><td>${esc(x.exp)}</td><td>${x.err?esc(x.err):esc(x.got)}</td></tr>`).join(&quot;&quot;)}</table></div>`}
function render(){
 const done=Object.keys(ok).length;$(&quot;sc&quot;).textContent=`Solved: ${done}/${N}`;
 $(&quot;pills&quot;).innerHTML=D.tasks.map((t,k)=>`<span class=&quot;pill ${k===i?&quot;on&quot;:&quot;&quot;} ${ok[k]?&quot;ok&quot;:&quot;&quot;}&quot; data-k=&quot;${k}&quot;>${k+1}. ${esc(t.title)}${ok[k]?&quot; ✓&quot;:&quot;&quot;}</span>`).join(&quot;&quot;)+`<span class=&quot;pill ${i===N?&quot;on&quot;:&quot;&quot;}&quot; data-k=&quot;${N}&quot;>Solutions</span>`;
 $(&quot;pills&quot;).querySelectorAll(&quot;.pill&quot;).forEach(p=>p.onclick=()=>{if(i<N&amp;&amp;$(&quot;ta&quot;))code[i]=$(&quot;ta&quot;).value;i=+p.dataset.k;render()});
 const B=$(&quot;body&quot;);
 if(i<N){const t=D.tasks[i];
  B.innerHTML=`<h3>${esc(t.title)}</h3><p class=&quot;story&quot;>${esc(t.story)}</p><div class=&quot;ask&quot;>${esc(t.ask).replace(/\`([^\`]+)\`/g,&quot;<code>$1</code>&quot;)}</div>
  <div class=&quot;ex&quot;><b>Examples</b>${[...new Set(t.tests.filter(x=>!/=>|lambda|__import__|raises\(/.test(x.call)).concat(t.tests))].slice(0,2).map(x=>esc(x.call)+&quot;  ->  &quot;+esc(J(x.expect))).join(&quot;\n&quot;)}</div>
  <textarea id=&quot;ta&quot; spellcheck=&quot;false&quot; rows=&quot;${Math.max(4,Math.max(t.solution.split(&quot;\n&quot;).length,t.starter.split(&quot;\n&quot;).length)+1)}&quot; placeholder=&quot;Write your ${t.lang===&quot;js&quot;?&quot;JavaScript&quot;:&quot;Python&quot;} code here.&quot;></textarea>
  <div class=&quot;go&quot;><button id=&quot;run&quot;>Run tests</button><button class=&quot;sec&quot; id=&quot;hb&quot;>${hint[i]?&quot;Hide hint&quot;:&quot;Hint&quot;}</button><button class=&quot;sec&quot; id=&quot;sb&quot;>${showsol[i]?&quot;Hide solution&quot;:&quot;Show solution&quot;}</button></div>
  ${hint[i]?`<div class=&quot;hint&quot;><b>Hint:</b> ${esc(t.hint)}</div>`:&quot;&quot;}${resHtml(i)}${showsol[i]?`<div class=&quot;sol&quot;><h5>Reference solution</h5><pre>${esc(t.solution)}</pre></div>`:&quot;&quot;}`;
  $(&quot;ta&quot;).value=code[i]!==undefined?code[i]:t.starter;$(&quot;ta&quot;).oninput=()=>{grow($(&quot;ta&quot;));fit()};grow($(&quot;ta&quot;));
  $(&quot;run&quot;).onclick=()=>run($(&quot;run&quot;));$(&quot;hb&quot;).onclick=()=>{code[i]=$(&quot;ta&quot;).value;hint[i]=!hint[i];render()};$(&quot;sb&quot;).onclick=()=>{code[i]=$(&quot;ta&quot;).value;showsol[i]=!showsol[i];render()};
 }else{
  B.innerHTML=`<h3>Solutions</h3><p class=&quot;story&quot;>Try each task yourself first. Come here to check your answer or to see one way of writing it.</p><div class=&quot;sols&quot;>${D.tasks.map((t,k)=>`<div class=&quot;s&quot;><h4>${k+1}. ${esc(t.title)}</h4><div class=&quot;sol&quot;><pre>${esc(t.solution)}</pre></div></div>`).join(&quot;&quot;)}</div>`}
fit();}
render();
window.addEventListener('load',fit);
</script></body></html>
"></iframe>
