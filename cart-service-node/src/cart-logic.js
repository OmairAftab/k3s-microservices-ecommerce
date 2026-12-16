export function normalizeQuantity(quantity) {
  return Number.isInteger(quantity) && quantity > 0 ? quantity : 1;
}

export function createCartItem({ productId, title, price, image, quantity }) {
  return {
    productId,
    title,
    price,
    image: image || '',
    quantity: normalizeQuantity(quantity)
  };
}

export function summarizeCart(items) {
  const totalQuantity = items.reduce((sum, item) => sum + item.quantity, 0);
  const totalPrice = items.reduce(
    (sum, item) => sum + item.quantity * item.price,
    0
  );

  return {
    items,
    totalQuantity,
    totalPrice: Number(totalPrice.toFixed(2))
  };
}
