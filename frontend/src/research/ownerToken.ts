/** Session tokens must match the backend owner-token rule. */
export function isOwnerToken(value: string): boolean {
  return /^[A-Za-z0-9_-]{8,128}$/.test(value);
}
