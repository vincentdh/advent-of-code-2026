import { $ } from "bun";

const CSI = `\x1b[`;

const RESIZE_STDOUT = await $`resize`.text()

export enum DECORATION {
    BOLD = 1,
    DIM = 2,
    ITALIC = 3,
    UNDERLINE = 4,
    BLINK = 5,
    FAST_BLINK = 6,
    REVERSE = 7,
    HIDDEN = 8,
    STRIKE_THROUGH = 9,
}

export enum COLOR {
    BLACK = 0,
    RED = 1,
    GREEN = 2,
    YELLOW = 3,
    BLUE = 4,
    PURPLE = 5,
    CYAN = 6,
    WHITE = 7,
};


export type TerminalStyle = {
    foreground?: COLOR
    background?: COLOR
    decorations?: Array<DECORATION>
    brightFg?: boolean
    brightBg?: boolean
    noReset?: boolean
}

export const RESET = `${CSI}0m`

export function getSgr(style: TerminalStyle): string {
    let code = style.noReset === true ? [] : [0]
    
    if (style.decorations !== undefined && style.decorations.length > 0)
        code.push(...style.decorations)

    if (style.foreground !== undefined) 
        code.push(30 + style.foreground + (style.brightFg ? 60: 0))
    
    if (style.background !== undefined) 
        code.push(40 + style.background + (style.brightBg ? 60: 0))

    if (code.length > 0 && !(code.length === 1 && code[0] === 0))
        return `${CSI}${code.join(';')}m`
    
    return ''
}

export function getSgrRgbBg(r: number,g: number,b:number):string {
    const code = [48,2,r,g,b]
    return `${CSI}${code.join(';')}m`
}

export function getTerminalSize(): {lines: number, cols: number} {
    const matches = RESIZE_STDOUT.match(/COLUMNS=(\d+).*LINES=(\d+)/m)
    if (matches && matches.length > 3) {
        console.error({lines: matches[2], cols: matches[1]})
        return {lines: matches[2], cols: matches[1]}
    }

    return {lines: 0, cols:0}
}