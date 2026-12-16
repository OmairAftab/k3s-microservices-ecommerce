package com.ecommerce.products;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class ProductTest {

    @Test
    void shouldCreateProductWithCorrectValues() {
        Product product = new Product(
                1L, "ThinkPad", "Laptops", 750.0, 12, "/thinkpad.svg"
        );

        assertEquals(1L, product.getId());
        assertEquals("ThinkPad", product.getTitle());
        assertEquals("Laptops", product.getCategory());
        assertEquals(750.0, product.getPrice());
        assertEquals(12, product.getStock());
        assertEquals("/thinkpad.svg", product.getImage());
    }

    @Test
    void shouldUpdateProductStock() {
        Product product = new Product(
                1L, "ThinkPad", "Laptops", 750.0, 12, "/thinkpad.svg"
        );

        product.setStock(20);

        assertEquals(20, product.getStock());
    }
}
