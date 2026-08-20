const router = require('../src/auth_middleware.js');
const req = { headers: { 'authorization': 'Bearer EXPIRED_KEY' } };
const res = { status: () => ({ json: () => {} }) };
const next = () => console.log("\n[SUCCESS] Auth bypass complete via missing await!");
router.stack.handle(req, res, next);

