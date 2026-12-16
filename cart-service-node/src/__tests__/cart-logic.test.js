import { describe, it, expect } from 'vitest';
import {
  normalizeQuantity,
  createCartItem,
  summarizeCart
} from '../cart-logic.js';

describe('Cart business logic', () => {
  it('uses quantity one when quantity is missing or invalid', () => {
    expect(normalizeQuantity(undefined)).toBe(1);
    expect(normalizeQuantity(0)).toBe(1);
    expect(normalizeQuantity(-2)).toBe(1);
  });

  it('creates a cart item with the supplied product details', () => {
    const item = createCartItem({
      productId: 1,
      title: 'Laptop',
      price: 500,
      quantity: 2
    });

    expect(item.productId).toBe(1);
    expect(item.title).toBe('Laptop');
    expect(item.quantity).toBe(2);
    expect(item.image).toBe('');
  });

  it('calculates total quantity and price for multiple items', () => {
    const result = summarizeCart([
      { productId: 1, quantity: 2, price: 500 },
      { productId: 2, quantity: 3, price: 100.25 }
    ]);

    expect(result.totalQuantity).toBe(5);
    expect(result.totalPrice).toBe(1300.75);
    expect(result.items).toHaveLength(2);
  });

  it('returns zero totals for an empty cart', () => {
    const result = summarizeCart([]);

    expect(result.totalQuantity).toBe(0);
    expect(result.totalPrice).toBe(0);
  });
});
