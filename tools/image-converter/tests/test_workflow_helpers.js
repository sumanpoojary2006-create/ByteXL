// Every helper the Course sync page calls while a sync runs must still exist (one was lost in an edit and a sync ended with "schedule is not defined").
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/../workflow.html', 'utf8');
const js = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n');
const need = ['schedule', 'renderCards', 'renderDetails', 'update', 'form', 'chipsFor', 'view', 'onTick', 'onTally', 'publish', 'checkFile', 'showCompletion', 'loadMine'];
const missing = need.filter(n => !new RegExp('function\\s+' + n + '\\s*\\(|(?:const|let)\\s+' + n + '\\s*=').test(js));
if (missing.length) { console.error('Missing helpers: ' + missing.join(', ')); process.exit(1); }
console.log('Sync page helpers present.');
