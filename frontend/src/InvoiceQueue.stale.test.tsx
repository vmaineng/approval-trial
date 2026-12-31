import { render, screen } from "@testing-library/react";
import { expect, test, vi } from "vitest";
import { InvoiceQueue } from "./InvoiceQueue";

test("does not show the previous user's invoices", async () => {
  const anaResponse = {
    json: async () => ({
      items: [{ id: 1, vendor: "Bright Ads", amount: 0.1, status: "pending" }],
    }),
  };
  const neverArrives = new Promise(() => {});
  vi.stubGlobal(
    "fetch",
    vi
      .fn()
      .mockResolvedValueOnce(anaResponse)
      .mockReturnValueOnce(neverArrives),
  );

  const { rerender } = render(<InvoiceQueue userId="ana" />);
  await screen.findByText(/Bright Ads/);

  rerender(<InvoiceQueue userId="ben" />); // switch users

  expect(screen.queryByText(/Bright Ads/)).toBeNull();
});
