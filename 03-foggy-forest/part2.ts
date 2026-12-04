import { parseArgs } from "util";
import { countSquares } from "./lib/countSquares2";
import { COLOR, DECORATION, getSgr, RESET } from "../terminal-colors";

const sgrError = getSgr({
    foreground: COLOR.RED,
    background: COLOR.YELLOW,
    brightBg: true,
    decorations: [DECORATION.BLINK, DECORATION.BOLD, DECORATION.UNDERLINE],
});
const sgrSuccess = getSgr({ foreground: COLOR.GREEN, brightFg: true });

const { values } = parseArgs({
    args: Bun.argv,
    options: {
        file: {
            type: "string",
        },
    },
    strict: true,
    allowPositionals: true,
});

async function readInputFile(path: string): Promise<string> {
    const file = Bun.file(path);
    const content = await file.text();
    return content.trim();
}

if (values.file === undefined) {
    console.error("Input file needed.");
    process.exit(1);
}

const rawFile = await readInputFile(values.file);

type TestInput = {
    string: string;
    result: number;
};

let inputs: Array<TestInput> = [];

inputs.push({ string: "#...#\n.....\n.....\n.....\n#...#\n", result: 1 });
inputs.push({ string: ".#...\n....#\n.....\n#....\n...#.\n", result: 1 });
inputs.push({ string: "..#..\n.....\n#...#\n.....\n..#..\n", result: 1 });
inputs.push({
    string: "....#..\n.......\n#......\n.......\n......#\n.......\n..#....\n",
    result: 1,
});
inputs.push({
    string: "#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#\n",
    result: 6,
});
inputs.push({
    string: "..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..\n",
    result: 6,
});
inputs.push({ string: "#.###\n.##.#\n##.##\n.#.#.\n.##.#\n", result: 5 });
inputs.push({
    string: "#######\n#######\n#######\n#######\n#######\n#######\n#######\n",
    result: 196,
});

inputs.forEach((input, idx) => {
    process.stdout.write(`----Test #${idx}----\n`);
    process.stdout.write(`Pattern:\n\n${input.string}\n`);

    const { squares, loops } = countSquares(input.string);

    process.stdout.write(
        `Found ${squares} of ${input.result} square(s) doing ${loops} loop(s)\n\n`,
    );

    if (squares !== input.result) {
        process.stdout.write(`${sgrError}Example ${idx} failed :(${RESET}\n`);
        process.exit(1);
    } else {
        process.stdout.write(`${sgrSuccess}Passed!${RESET}\n`);
    }
});

const result =countSquares(rawFile)
process.stdout.write(`\n\n${sgrSuccess}The input file contains ${result.squares} squares.
Took ${result.loops} loops.
${RESET}\n`);

