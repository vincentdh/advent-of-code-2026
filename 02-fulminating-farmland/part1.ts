import { parseArgs } from 'util'

const { values } = parseArgs({
  args: Bun.argv,
  options: {
    program: {
      type: "string"
    },
  },
  strict: true,
  allowPositionals: true
})

const program = (values.program as string).trim()
  .replaceAll('r', '0')
  .replaceAll('o', '1')
  .replaceAll('y', '2')
  .replaceAll('g', '3')
  .replaceAll('b', '4')
  .replaceAll('v', '5')

let travel = 0
let lastPosition = 0

for (const wp of program) {
  const waypointVal = parseInt(wp)
  if (waypointVal <= lastPosition) {
    travel += 5 - lastPosition + waypointVal + 1
  } else {
    travel += waypointVal - lastPosition
  }
  lastPosition = waypointVal
}

console.log(`Travel distance: ${travel}`)