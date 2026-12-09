function groupOfX(string: string, size: number) {
    const groups = [];
    let i = 0;
    while (i * size < string.length) {
        groups.push(string.slice(i * size, i * size + size));
        i++;
    }
    return groups;
}

function replaceIfWild(pattern: string, group: string) {
    let output = "";

    pattern.split("").forEach((p, i) => {
        const chr = group[i];

        if (chr === undefined || chr === "?") {
            output += pattern[i];
            return;
        }
        if (pattern[i] === "?" || pattern[i] === chr) {
            output += chr;
            return;
        }
        throw new Error();
    });
    return output;
}

export function getCommand(
    barcode: string,
): { command: string; operations: number; length: number } {
    barcode = barcode.trim();

    let cmd = barcode;

    for (let i = 1; i < barcode.length; i++) {
        const groups = groupOfX(barcode, i);

        let pattern = "".padStart(i, "?");

        try {
            for (const group of groups) {
                pattern = replaceIfWild(pattern, group);
            }
        } catch {
            continue;
        }

        cmd = pattern;
        break;
    }

    cmd.replaceAll("?", "r");
    return { command: cmd, operations: cmd.length, length: barcode.length };
}
