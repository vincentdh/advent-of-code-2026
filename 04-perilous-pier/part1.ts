import { stringWidth } from "bun";
import { parseArgs } from "util";
import { getCommand } from "./lib/getCommand";
import { generateBarcode } from "./lib/printBarcode";
import { getTerminalSize } from "../terminal-colors";

async function readInputFile(path: string): Promise<string> {
    const file = Bun.file(path);
    const content = await file.text();
    return content.trim();
}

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


if (values.file === undefined) {
    console.error("Input file needed.");
    process.exit(1);
}
const rawInput = await readInputFile(values.file);

let total = 0;

const {cols} = getTerminalSize()
let pos = 0
for(const barcode of rawInput.split("\n")) {
    const command = getCommand(barcode)
    total += command.operations
    const coloredString = generateBarcode(command)
    if (pos + stringWidth(coloredString) >= cols ) {
        process.stdout.write(` \n${''.padStart(cols,'-')}\n`)
        pos = 0
    }
    pos += stringWidth(coloredString) + 1
    process.stdout.write(`${coloredString}`)
    if (pos <cols) process.stdout.write(" ")
}

process.stdout.write(` \n${''.padStart(cols,'-')}\n`)
console.log(`Total of operations: ${total}`)