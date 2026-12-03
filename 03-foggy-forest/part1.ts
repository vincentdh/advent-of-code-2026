import { parseArgs } from "util";
import { countSquares } from "./lib/countSquares";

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

inputs.push({ string: "#...#\n.....\n.....\n.....\n#...#", result: 1 });
inputs.push({ string: ".#..#\n.....\n.....\n.#..#\n.....", result: 1 });
inputs.push({ string: ".....\n.....\n.##..\n.##..\n.....", result: 1 });
inputs.push({ string: "#.###\n.##.#\n##.##\n.#.#.\n.##.#", result: 1 });
inputs.push({ string: "#..#\n.##.\n.##.\n#..#", result: 2 });
inputs.push({ string: "#...#\n.....\n..#.#\n.....\n#.#.#", result: 2 });
inputs.push({
    string: "#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#",
    result: 2,
});
inputs.push({ string: ".##..\n.##.#\n.....\n#.##.\n..##.", result: 2 });
inputs.push({ string: "#.#.#\n.....\n#.#.#\n.....\n#.#.#", result: 5 });
inputs.push({ string: "#####\n#####\n#####\n#####\n#####", result: 30 });

for (const input of inputs) {
    const squares = countSquares(input.string);

    if (squares !== input.result) {
        console.error("Example 1 failed :(");
        process.exit(1);
    }
}

countSquares(rawFile)