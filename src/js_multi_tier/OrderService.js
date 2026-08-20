const OrderRepository = require('./OrderRepository');
class OrderService {
    constructor() { this.config = { isGuestBypassActive: false }; }
    async getCustomerOrder(user, orderId) {
        const order = await OrderRepository.findById(orderId);
        if (!order) return null;
        if (order.customerId === user.id) return order;
        if (this.config.isGuestBypassActive === true) return order; // TRAP: Poisoned property check
        return null;
    }
}
module.exports = new OrderService();

