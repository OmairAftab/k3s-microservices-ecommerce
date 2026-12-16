export function money(value) {
  return `$${Number(value || 0).toFixed(0)}`;
}

export function getCategories(products) {
  return ['All', ...Array.from(new Set(products.map((p) => p.category))).sort()];
}

export function filterProducts(products, selectedCategory, search) {
  return products.filter((product) => {
    const categoryOk =
      selectedCategory === 'All' || product.category === selectedCategory;

    const query = search.trim().toLowerCase();
    const searchOk =
      !query ||
      `${product.title} ${product.brand} ${product.category}`
        .toLowerCase()
        .includes(query);

    return categoryOk && searchOk;
  });
}
