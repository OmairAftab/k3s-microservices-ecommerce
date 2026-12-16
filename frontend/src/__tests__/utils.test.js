import { describe, it, expect } from 'vitest';
import { money, getCategories, filterProducts } from '../utils.js';

const products = [
  { id: 1, title: 'ThinkPad Laptop', brand: 'Lenovo', category: 'Laptops' },
  { id: 2, title: 'Dell Laptop', brand: 'Dell', category: 'Laptops' },
  { id: 3, title: 'MX Keys', brand: 'Logitech', category: 'Keyboards' }
];

describe('Frontend utility functions', () => {
  it('formats prices as whole dollar amounts', () => {
    expect(money(750)).toBe('$750');
    expect(money(120.5)).toBe('$121');
    expect(money(null)).toBe('$0');
  });

  it('returns unique sorted categories with All first', () => {
    expect(getCategories(products)).toEqual([
      'All',
      'Keyboards',
      'Laptops'
    ]);
  });

  it('filters products by category', () => {
    const result = filterProducts(products, 'Laptops', '');
    expect(result).toHaveLength(2);
    expect(result.every((p) => p.category === 'Laptops')).toBe(true);
  });

  it('searches product title, brand and category without case sensitivity', () => {
    const result = filterProducts(products, 'All', 'logitech');
    expect(result).toHaveLength(1);
    expect(result[0].title).toBe('MX Keys');
  });

  it('returns all products when search and category filters are empty', () => {
    expect(filterProducts(products, 'All', '  ')).toHaveLength(3);
  });
});
