type Coordinate = { x: number; y: number };


const coordinatesDelta = (p1: Coordinate, p2: Coordinate): Coordinate => {
    return {
        x: p2.x - p1.x,
        y: p2.y - p1.y,
    };
};

export function countSquares(
    rawInput: string,
): { squares: number; loops: number } {
    const string = rawInput.replaceAll("\n", "");
    const lineLength = rawInput.indexOf("\n");
    const nbLines = rawInput.trim().split("\n").length;
    let squares = 0;
    let loops = 0;

    const indexToXY = (idx: number): Coordinate => {
        const xy = { x: -1, y: -1 };
        xy.y = Math.floor(idx / lineLength) + 1;
        xy.x = idx % lineLength + 1;
        return xy;
    };

    const isValidCoord = (p: Coordinate): boolean => {
        return p.x > 0 && p.y > 0 && p.x <= lineLength && p.y <= nbLines;
    };

    const xyToIndex = (p: Coordinate): number => {
        return (p.y - 1) * lineLength + (p.x - 1);
    };

    let posP1 = string.indexOf("#");
    while (posP1 !== -1) {
        const p1 = indexToXY(posP1);
        let posP2 = string.indexOf("#", posP1 + 1);
        while (posP2 !== -1) {
            loops++;
            const p2 = indexToXY(posP2);
            if (posP2 < posP1) {
                throw new Error("AWEFAWEF");
            }

            const delta = coordinatesDelta(p1, p2);

            const p3 = p2.x > p1.x
                ? {
                    x: p1.x - delta.y,
                    y: p1.y + delta.x,
                }
                : {
                    x: p1.x + delta.y,
                    y: p1.y - delta.x,
                };
            const posP3 = xyToIndex(p3);

            if (
                isValidCoord(p3) && posP3 > posP1 && posP3 > posP2 &&
                string[posP3] === "#"
            ) {
                const p4 = { x: p3.x + delta.x, y: p3.y + delta.y };
                const posP4 = xyToIndex(p4);
                if (string[posP4] === "#") {
                    squares++;
                }
            }

            posP2 = string.indexOf("#", posP2 + 1);
        }
        posP1 = string.indexOf("#", posP1 + 1);
    }

    return { squares, loops };
}
