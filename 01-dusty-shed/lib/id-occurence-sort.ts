export function desc(a: [string, number], b: [string, number]) {

    if (a[1] === b[1]) return 0
    // Most frequent ids will be in the firsts positions
    return (a[1] < b[1]) ? 1 : -1;
}

export function asc(a: [string, number], b: [string, number]) {

    if (a[1] === b[1]) return 0
    // Lease frequent ids will be in the firsts positions
    return (a[1] < b[1]) ? -1 : 1;
}