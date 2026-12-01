import { describe, expect, it } from "bun:test";
import { reverseIdOccurenceSort } from "../../lib/reverse-id-occurence-sort";

describe("Reverse ID-Occurence sort", () => {
    it("sort the highest occurence first", () => {
        const values: Array<[string, number]> = [
            ["a", 1],
            ["b", 2],
            ["c", 4],
            ["d", 3],
        ];

        const sortedValues = values.sort(reverseIdOccurenceSort);

        expect(sortedValues).toEqual([
            ["c", 4],
            ["d", 3],
            ["b", 2],
            ["a", 1],
        ]);
    });
});
