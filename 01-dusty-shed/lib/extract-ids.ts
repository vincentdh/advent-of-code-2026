export function extractIds(values: Array<[string,number]>) {
    const ids = values.map(([id])=> id)
    return ids
}