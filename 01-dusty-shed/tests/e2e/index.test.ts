import {describe, expect, it} from "bun:test"

describe('E2E index.ts', () => {
    it('must get the right answer', async () => {
        const proc = Bun.spawn(['bun', 'index.ts', 'tests/fixtures/input-sample.txt'])
        const result = await proc.stdout.text()

        expect(result).toStartWith("Answer is: 186276")
    })
})