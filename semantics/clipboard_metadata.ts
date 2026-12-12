'use t2 static'
// Scalar public access to pinned metadata; no native clipboard action is run.
import {jsClipboardMethods} from './electron_clipboard_metadata.ts'
export function clipboardMethodCount():number {return jsClipboardMethods().length}
export function clipboardMethodName(index:number):string {return jsClipboardMethods()[index].name}
export function clipboardMethodLength(index:number):number {return jsClipboardMethods()[index].length}
export function clipboardMethodAsync(index:number):boolean {return jsClipboardMethods()[index].async}
export function clipboardMethodSource(index:number):string {return jsClipboardMethods()[index].text}
