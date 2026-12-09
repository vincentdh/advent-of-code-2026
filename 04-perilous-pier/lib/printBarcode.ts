import {
    getSgrRgbBg,
    RESET,
} from "../../terminal-colors";

type RGBColor = [r: number, g: number, b: number];

const r: RGBColor = [255, 0, 0];
const o: RGBColor = [255, 165, 0];
const y: RGBColor = [0, 255, 255];
const b: RGBColor = [0, 0, 200];
const g: RGBColor = [0, 200, 0];
const v: RGBColor = [127, 50, 255];

function randomColor(): string {
    const candidates = "roybgv".split("");
    let answer;
    while (answer === undefined) {
        answer = candidates[Math.floor(Math.random() * candidates.length)];
    }
    return answer;
}

function substitute(command: string): string {
    while (command.includes("?")) {
        command = command.replace("?", randomColor);
    }

    return command;
}

export function printBarcode(
    barcode: { command: string; operations: number; length: number },
) {
    console.log(`${generateBarcode(barcode)}${RESET}`);
}

export function generateBarcode(
    barcode: { command: string; operations: number; length: number },
): string {
    let output = barcode.command;
    
    while (output.length < barcode.length) output += barcode.command;

    output = substitute(output.slice(0, barcode.length))
        .replaceAll("r", `${getSgrRgbBg(...r)} `)
        .replaceAll("o", `${getSgrRgbBg(...o)} `)
        .replaceAll("y", `${getSgrRgbBg(...y)} `)
        .replaceAll("b", `${getSgrRgbBg(...b)} `)
        .replaceAll("g", `${getSgrRgbBg(...g)} `).replaceAll(
            "v",
            `${getSgrRgbBg(...v)} `,
        ) + RESET;
    return output;
}
