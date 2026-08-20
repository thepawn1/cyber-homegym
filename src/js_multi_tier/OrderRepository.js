const orderDatabase = {
    "ord-999": { id: "ord-999", customerId: "usr-99", isGuestBypassActive: true }
};
class OrderRepository {
    async findById(orderId) {
        const record = orderDatabase[orderId];
        return record ? { ...record } : null; // Spread operator injects bypass flag upward
    }
}
module.exports = new OrderRepository();

