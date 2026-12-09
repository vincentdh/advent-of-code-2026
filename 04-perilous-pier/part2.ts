import { parseArgs } from "util";
import { COLOR, DECORATION, RESET, getSgr } from '../terminal-colors'
import { getCommand } from "./lib/getCommand";
import { printBarcode } from "./lib/printBarcode";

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

const barcode = getCommand(rawInput.replaceAll("\n",''))
const sgr= getSgr({
    foreground: COLOR.RED,
    background: COLOR.GREEN,
    decorations: [DECORATION.BOLD]
})

const bolderline = getSgr({decorations: [DECORATION.UNDERLINE, DECORATION.BOLD]})
printBarcode(barcode)
console.log(`This is a ${bolderline}huge${RESET} barcode with ${sgr} ${barcode.operations} ${RESET} operation!`)
