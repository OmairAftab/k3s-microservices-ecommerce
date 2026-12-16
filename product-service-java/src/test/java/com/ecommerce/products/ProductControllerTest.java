package com.ecommerce.products;

import io.micrometer.core.instrument.simple.SimpleMeterRegistry;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class ProductControllerTest {

    private ProductRepository repository;
    private ProductController controller;

    @BeforeEach
    void setUp() {
        repository = mock(ProductRepository.class);
        controller = new ProductController(repository, new SimpleMeterRegistry());
    }

    @Test
    void shouldReturnAllProducts() {
        List<Product> products = List.of(
                new Product(1L, "ThinkPad", "Laptops", 750.0, 12, "/thinkpad.svg")
        );
        when(repository.findAll()).thenReturn(products);

        List<Product> result = controller.getProducts();

        assertEquals(1, result.size());
        assertEquals("ThinkPad", result.get(0).getTitle());
        verify(repository).findAll();
    }

    @Test
    void shouldReturnProductById() {
        Product product = new Product(
                1L, "ThinkPad", "Laptops", 750.0, 12, "/thinkpad.svg"
        );
        when(repository.findById(1L)).thenReturn(Optional.of(product));

        Product result = controller.getProductById(1L);

        assertEquals("ThinkPad", result.getTitle());
        verify(repository).findById(1L);
    }

    @Test
    void shouldReturnNotFoundForUnknownProduct() {
        when(repository.findById(999L)).thenReturn(Optional.empty());

        ResponseStatusException exception = assertThrows(
                ResponseStatusException.class,
                () -> controller.getProductById(999L)
        );

        assertEquals(404, exception.getStatusCode().value());
    }
}
