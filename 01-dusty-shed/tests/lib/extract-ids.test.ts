import { describe, expect, it } from "bun:test";
import { extractIds } from "../../lib/extract-ids";

describe("Extract Ids", () => {
    it("returns only the ids", () => {
        const values: Array<[string, number]> = [
            ["c", 4],
            ["d", 3],
            ["b", 2],
            ["a", 1],
        ];

        const result = extractIds(values);

        expect(result).toEqual(["c", "d", "b", "a"]);
    });
});
