import { render, screen } from "@testing-library/react";

import { SourceNotice } from "./SourceNotice";
import { correspondingSource } from "./sourceUrl";

describe("source notice", () => {
  it("shows the source and full license with no account needed", () => {
    render(<SourceNotice />);
    expect(screen.getByText(/Без гарантий/i)).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "Исходный код" })).toHaveAttribute(
      "href",
      "https://github.com/xlebakk/journal",
    );
    expect(screen.getByRole("link", { name: "AGPL-3.0" })).toHaveAttribute(
      "href",
      "/licenses/AGPL-3.0.txt",
    );
  });

  it("lets a deployed fork link to its exact corresponding source", () => {
    expect(correspondingSource("https://example.org/fork/tree/abc123")).toBe(
      "https://example.org/fork/tree/abc123",
    );
    expect(correspondingSource("javascript:alert(1)")).toBe("https://github.com/xlebakk/journal");
    expect(correspondingSource("https://name:password@example.org")).toBe(
      "https://github.com/xlebakk/journal",
    );
  });
});
