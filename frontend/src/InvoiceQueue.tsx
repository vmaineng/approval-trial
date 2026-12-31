import { useEffect, useState } from "react";

type Invoice = { id: number; vendor: string; amount: number; status: string };

export function InvoiceQueue({ userId }: { userId: string }) {
  const [items, setItems] = useState<Invoice[]>([]);

  useEffect(() => {
    let ignore = false;
    setItems([]);

    fetch("/invoices", { headers: { "X-User-Id": userId } })
      .then((r) => r.json())
      .then((data) => {
        if (!ignore) {
          setItems(data.items);
        }
      });
    return () => {
      ignore = true;
    };
  }, [userId]);

  async function approve(id: number) {
    await fetch(`/invoices/${id}/approve`, {
      method: "POST",
      headers: { "X-User-Id": userId },
    });
    setItems(
      items.map((i) => (i.id === id ? { ...i, status: "approved" } : i)),
    );
  }

  return (
    <ul>
      {items.map((i) => (
        <li key={i.id}>
          {i.vendor}: ${i.amount.toFixed(2)} ({i.status})
          <button
            disabled={i.status !== "pending"}
            onClick={() => approve(i.id)}
          >
            Approve
          </button>
        </li>
      ))}
    </ul>
  );
}
