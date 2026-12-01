import {describe, expect, it} from 'bun:test'
import { join } from 'node:path'
import { loadFile } from '../../lib/load-file'

const FILE_CONTENT = `57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76`

const fixture = (name: string) => join(import.meta.dir, '../fixtures', name);

describe('Load file', () => {
    it('reads correctly, no whitespace around the values', async () =>{
        expect(await loadFile(fixture('input-sample.txt'))).toMatch(FILE_CONTENT)
    })
})