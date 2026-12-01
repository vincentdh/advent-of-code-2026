export function reverseIdOccurenceSort(a: [string, number], b: [string, number]) {

    if (a[1] === b[1]) return 0
    // I want a reverse sort, so most frequent ids will be in the firsts positions
    return (a[1] < b[1]) ? 1 : -1;
}