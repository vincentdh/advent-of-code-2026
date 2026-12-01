type Id = string
type Occurence = number

const fh = Bun.file('input.txt')
const content = await fh.text()
const ids = content.split("\n")

const idMap: Map<Id, Occurence> = new Map()

for (const id of ids) {
    // idMap.get will return the value if the ID exists in the map or `undefined`
    // if it doesn't an the `??` operator will set the value to 0 in this case.
    // Simply add one and we ha the new occurence to set.
    const occurence = (idMap.get(id) ?? 0) + 1

    // I set the new occurence value wether the ID exists or not. If if dosen't
    // exists, it will add it, otherwise update the value
    idMap.set(id, occurence)
}

const sortFunction = (a: [Id, Occurence], b: [Id, Occurence]) => {
    if (a[1] === b[1]) return 0
    // I want a reverse sort, so most frequent ids will be in the firsts positions
    return (a[1] < b[1]) ? 1 : -1;
}

const sortedIds: Array<[Id, Occurence]> = [...idMap].sort(sortFunction)

// Get a slice from 0 to 2 to have the most frequent ids and map to get only the
// numerical value for the ids
const mostFrequentIds = sortedIds.slice(0,2).map(([id, value]) => {
    return parseInt(id)
})


// Multiply them
const answer = mostFrequentIds.reduce((acc, val) => {
    return acc * val
})

// Show the value
console.log(`The answer is: ${answer}`)




