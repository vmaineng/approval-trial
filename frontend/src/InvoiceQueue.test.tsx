import { render, screen } from "@testing-library/react";
import { expect, test, vi } from "vitest";
import { InvoiceQueue } from "./InvoiceQueue";

test("shows invoices", async () => {
  vi.stubGlobal("fetch", vi.fn().mockResolvedValue({
    json: async () => ({ items: [{ id: 1, vendor: "Bright Ads", amount: 0.1, status: "pending" }] }),
  }));
  render(<InvoiceQueue userId="ana" />);
  expect(await screen.findByText(/Bright Ads/)).toBeTruthy();
});
