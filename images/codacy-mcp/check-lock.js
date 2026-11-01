// Refuses a lock in which any package lacks a sha512 integrity or resolves outside the npm registry.
'use strict';
const lock = require(process.argv[2]);
const bad = Object.entries(lock.packages || {})
  .filter(([path, p]) => path !== '' && !p.link)
  .filter(([, p]) => !(p.integrity || '').startsWith('sha512-') || !(p.resolved || '').startsWith('https://registry.npmjs.org/'))
  .map(([path]) => path);
if (lock.lockfileVersion !== 3 || bad.length > 0) {
  console.error('lock check failed: lockfileVersion', lock.lockfileVersion, 'bad entries', bad);
  process.exit(1);
}
console.log('lock check passed:', Object.keys(lock.packages).length - 1, 'packages');
