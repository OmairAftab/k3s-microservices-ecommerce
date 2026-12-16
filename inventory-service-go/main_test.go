package main

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestHealthHandler(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/health", nil)
	rec := httptest.NewRecorder()

	healthHandler(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected status 200, got %d", rec.Code)
	}

	var body map[string]string
	if err := json.Unmarshal(rec.Body.Bytes(), &body); err != nil {
		t.Fatalf("invalid JSON response: %v", err)
	}

	if body["status"] != "UP" {
		t.Errorf("expected status UP, got %q", body["status"])
	}
}

func TestInventoryHandlerReturnsExistingProduct(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/api/inventory/1", nil)
	rec := httptest.NewRecorder()

	inventoryHandler(rec, req)

	if rec.Code != http.StatusOK {
		t.Fatalf("expected status 200, got %d", rec.Code)
	}

	var item InventoryItem
	if err := json.Unmarshal(rec.Body.Bytes(), &item); err != nil {
		t.Fatalf("invalid JSON response: %v", err)
	}

	if item.ProductID != "1" {
		t.Errorf("expected product ID 1, got %q", item.ProductID)
	}
	if item.Quantity != 12 {
		t.Errorf("expected quantity 12, got %d", item.Quantity)
	}
	if !item.Available {
		t.Error("expected product to be available")
	}
}

func TestInventoryHandlerReturnsNotFoundForUnknownProduct(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/api/inventory/999", nil)
	rec := httptest.NewRecorder()

	inventoryHandler(rec, req)

	if rec.Code != http.StatusNotFound {
		t.Errorf("expected status 404, got %d", rec.Code)
	}
}

func TestInventoryHandlerRejectsMissingProductID(t *testing.T) {
	req := httptest.NewRequest(http.MethodGet, "/api/inventory/", nil)
	rec := httptest.NewRecorder()

	inventoryHandler(rec, req)

	if rec.Code != http.StatusBadRequest {
		t.Errorf("expected status 400, got %d", rec.Code)
	}
}
