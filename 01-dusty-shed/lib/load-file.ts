export async function loadFile(path: string) {
    const fileHandler = Bun.file(path)
    
    // Read the text, trim the whitespaces.
    const content = (await fileHandler.text()).trim()

    return content
}