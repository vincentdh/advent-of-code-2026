export function countSquares(rawInput: string): number {
    const lines = rawInput.split("\n");
    let squares = 0;
    let loops = 0;

    // Stop at `lines.length - 2` as no squares exists without 4 corners.
    for (let y = 0; y <= lines.length - 2; y++) {
        const line = lines[y];

        if (line === undefined) {
            console.error(
                "Snowball hit you in the face! ... line is undefined, WTF?!",
            );
            break;
        }

        let x = line.indexOf("#");
        // Done check for square if we have less than 2 columns to check...
        if (x <= line.length - 2) {
            while (x !== -1) {
                for (
                    let i = 1;
                    i <= Math.min(line.length - x, lines.length - y);
                    i++
                ) {
                    loops++;
                    const oppositeLine = lines[y + i];
                    if (oppositeLine === undefined) continue;

                    if (
                        line[x + i] === "#" && oppositeLine[x] === "#" &&
                        oppositeLine[x + i] === "#"
                    ) {
                        squares++;
                    }
                }
                x = line.indexOf("#", x + 1);
            }
        }
    }
    console.log(`Finding ${squares} square(s) doing ${loops} loop(s)`)
    return squares;
}
