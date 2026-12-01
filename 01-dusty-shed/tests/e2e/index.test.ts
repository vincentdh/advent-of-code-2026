import {describe, expect, it} from "bun:test"

describe('E2E index.ts', () => {
    it('must get the right answer for part 1 example', async () => {
        const proc = Bun.spawn(['bun', 'index.ts', '--list=tests/fixtures/input-sample.txt'])
        const result = await proc.stdout.text()

        expect(result).toStartWith("Answer is: 186276")
    })
    it('must get the right answer for part 2 example', async () => {
        const proc = Bun.spawn(['bun', 'index.ts', '--list=tests/fixtures/input-sample.txt', '--part2'])
        const result = await proc.stdout.text()

        expect(result).toStartWith("Answer is: 193050")
    })
})