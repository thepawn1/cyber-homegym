const express = require('express');
const router = express.Router();
const OrderService = require('./OrderService');

router.get('/lookup', async (req, res) => {
    try {
        const authenticatedUser = req.session?.user; 
        if (!authenticatedUser) return res.status(401).json({ error: 'Unauthenticated' });
        const orderData = await OrderService.getCustomerOrder(authenticatedUser, req.query.orderId);
        return res.status(200).json(orderData || { error: 'Not found' });
    } catch (e) { return res.status(500).end(); }
});
module.exports = router;

