const UPSTREAM = "https://github.com/xlebakk/journal";

/** A deploying fork can point to its corresponding source, instead of upstream. */
export function correspondingSource(configured = import.meta.env.VITE_SOURCE_URL): string {
  if (!configured) return UPSTREAM;
  try {
    const url = new URL(configured);
    if (url.protocol === "https:" && !url.username && !url.password) return url.href;
  } catch {
    // A missing or invalid build setting should not break the login page.
  }
  return UPSTREAM;
}
