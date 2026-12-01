import { describe, expect, it } from "bun:test";
import { asc, desc } from "../../lib/id-occurence-sort";

describe("Reverse ID-Occurence sort", () => {
    it("sort the highest occurence first", () => {
        const values: Array<[string, number]> = [
            ["a", 1],
            ["b", 2],
            ["c", 4],
            ["d", 3],
        ];

        const sortedValues = values.sort(desc);

        expect(sortedValues).toEqual([
            ["c", 4],
            ["d", 3],
            ["b", 2],
            ["a", 1],
        ]);
    });    
    it("sort the lowest occurence first", () => {
        const values: Array<[string, number]> = [
            ["a", 1],
            ["b", 2],
            ["c", 4],
            ["d", 3],
        ];

        const sortedValues = values.sort(asc);

        expect(sortedValues).toEqual([
            ["a", 1],
            ["b", 2],
            ["d", 3],
            ["c", 4],
        ]);
    });
});
