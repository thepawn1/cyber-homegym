const router = require('../src/js_multi_tier/OrderController.js');
const req = { session: { user: { id: "usr-42" } }, query: { orderId: "ord-999" } };
const res = { status: () => ({ json: (m) => console.log(`\n[SUCCESS] Cross-File Object Injection Leaked:`, m) }) };
router.stack.find(l => l.route).route.stack.handle(req, res, () => {});

