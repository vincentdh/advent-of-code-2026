export function createMap(ids: Array<string>): Map<string, number> {
    const map: Map<string, number> = new Map();

    for (const id of ids) {
        // map.get will return the value if the ID exists in the map or `undefined`
        // if it doesn't an the `??` operator will set the value to 0 in this case.
        // Simply add one and we ha the new occurence to set.
        const occurence = (map.get(id) ?? 0) + 1;

        // I set the new occurence value wether the ID exists or not. If if dosen't
        // exists, it will add it, otherwise update the value
        map.set(id, occurence);
    }
    
    return map;
}
