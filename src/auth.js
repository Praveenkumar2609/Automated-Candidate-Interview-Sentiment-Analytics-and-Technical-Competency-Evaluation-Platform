const bcrypt = require('bcryptjs');

function createAuthStore() {
  return {
    users: []
  };
}

async function registerUser(store, userData) {
  const existingUser = store.users.find((user) => user.email === userData.email);
  if (existingUser) {
    return { success: false, message: 'User already exists' };
  }

  const hashedPassword = await bcrypt.hash(userData.password, 10);
  const newUser = {
    id: Date.now().toString(),
    name: userData.name,
    email: userData.email,
    password: hashedPassword,
    role: userData.role || 'candidate'
  };

  store.users.push(newUser);
  return { success: true, user: newUser };
}

async function authenticateUser(store, email, password) {
  const user = store.users.find((entry) => entry.email === email);
  if (!user) {
    return { success: false, message: 'Invalid credentials' };
  }

  const isValidPassword = await bcrypt.compare(password, user.password);
  if (!isValidPassword) {
    return { success: false, message: 'Invalid credentials' };
  }

  return { success: true, user };
}

module.exports = {
  createAuthStore,
  registerUser,
  authenticateUser
};
