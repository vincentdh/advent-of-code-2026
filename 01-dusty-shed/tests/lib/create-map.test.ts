import { describe, expect, it } from "bun:test";
import { createMap } from "../../lib/create-map";

describe('Create Map', () => {
    it('map the ids with occurence when the id = occurences',() => {
        // Test the mapping where IDs and occurence are the same
        const TEST_IDS = ["1", "2", "2", "3", "3", "3", "4", "4", "4", "4"];

        const result = createMap(TEST_IDS)

        expect(result).toEqual(new Map([
            ["1",1],
            ["2",2],
            ["3",3],
            ["4",4]
        ]))
    })

    it('count correctly the number of occurence', () => {
        // Test five times the ID 1.
        const TEST_IDS = ["1","1","1","1","1"]

        const result = createMap(TEST_IDS)

        expect(result).toEqual(new Map([["1", 5]]))
    })
})