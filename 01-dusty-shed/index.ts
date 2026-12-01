import { loadFile } from "./lib/load-file"
import { createMap } from "./lib/create-map"
import { asc, desc } from "./lib/id-occurence-sort"
import { extractIds } from "./lib/extract-ids"
import {parseArgs} from 'util'

const {values} = parseArgs({
    args: Bun.argv,
    options: {
        list: {
            type: "string"
        },
        part2: {
            type: "boolean"
        }
    },
    strict: true,
    allowPositionals: true
})

const filePath = values.list
const part2 = values.part2
if (filePath === undefined) {
    console.error('No input file')
    process.exit(1)
}

const data = await loadFile(filePath)

const map = createMap(data.split("\n"))

const sortedArray = [...map].sort(part2 ? asc : desc)

const ids = extractIds(sortedArray)

if (ids.length >= 3) {
    const id1 = parseInt(ids[0]!)
    const id2 = parseInt(ids[1]!)
    const id3 = parseInt(ids[2]!)
    console.log(`Answer is: ${id1 * id2 * id3}`)
} else {
    console.error('Not enough ids...')
}

console.log('Merry christmas!')

