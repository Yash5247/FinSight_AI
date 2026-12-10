import { describe, expect, it } from "vitest";
import { isOwnerToken } from "./ownerToken";

describe("owner token", () => {
  it("accepts a session token and rejects a short one", () => {
    expect(isOwnerToken("owner-token-1")).toBe(true);
    expect(isOwnerToken("short")).toBe(false);
  });
});
