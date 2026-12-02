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

function findFarthestWaypointFrom(program: string, from: number): number {
  for (let i = 0; i < 5; i++) {
    const farthest = (5 + 3 - i) % 5
    if (program.indexOf(farthest.toString()) !== -1) {
      return farthest;
    }
  }
  return -1;
}

function numerizeWaypoints(program: string): string {
  return program.trim()
    .replaceAll('r', '0')
    .replaceAll('o', '1')
    .replaceAll('y', '2')
    .replaceAll('g', '3')
    .replaceAll('b', '4')
    .replaceAll('v', '5')
}

function letterizeWaypoints(program: string): string {
  return program.trim()
    .replaceAll('0', 'r')
    .replaceAll('1', 'o')
    .replaceAll('2', 'y')
    .replaceAll('3', 'g')
    .replaceAll('4', 'b')
    .replaceAll('5', 'v')
}

function rearrangeProgram(program: string): string {
  program = numerizeWaypoints(program);
  if (!program.match(/^[0-5]+$/)) {
    console.error(`Invalid program: ${program}`)
    process.exit(1)
  }
  const progArr = program.split('')
  progArr.sort()

  const rearranged = progArr.splice(0, progArr.lastIndexOf('0') + 1)
  progArr.sort((a, b) => parseInt(b) - parseInt(a))
  rearranged.push(...progArr)
  return rearranged.join('')
}

console.log(`
Original Program:\t\t${values.program as string}
Rearranged Program:\t\t${letterizeWaypoints(rearrangeProgram(values.program as string))}`)

let travel = 0
let lastPosition = 0

const program = rearrangeProgram(values.program as string)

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