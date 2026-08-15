const test = require('node:test');
const assert = require('node:assert/strict');
const { registerUser, authenticateUser, createAuthStore } = require('../src/auth');

test('registerUser stores a user with hashed password', async () => {
  const store = createAuthStore();
  const result = await registerUser(store, {
    name: 'Dana Lee',
    email: 'dana@example.com',
    password: 'StrongPass123!',
    role: 'candidate'
  });

  assert.equal(result.success, true);
  assert.equal(store.users.length, 1);
  assert.notEqual(store.users[0].password, 'StrongPass123!');
  assert.equal(store.users[0].role, 'candidate');
});

test('authenticateUser rejects invalid credentials and accepts valid ones', async () => {
  const store = createAuthStore();
  await registerUser(store, {
    name: 'Sam Patel',
    email: 'sam@example.com',
    password: 'Secure123!',
    role: 'admin'
  });

  const invalid = await authenticateUser(store, 'sam@example.com', 'wrong');
  const valid = await authenticateUser(store, 'sam@example.com', 'Secure123!');

  assert.equal(invalid.success, false);
  assert.equal(valid.success, true);
  assert.equal(valid.user.role, 'admin');
});
