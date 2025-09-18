export type Listener = (count: number) => void

let count = 0
const listeners = new Set<Listener>()

function notify() {
  for (const l of listeners) l(count)
}

export function startLoading() {
  count += 1
  notify()
}

export function endLoading() {
  count = Math.max(0, count - 1)
  notify()
}

export function subscribe(listener: Listener) {
  listeners.add(listener)
  // initial call
  listener(count)
  return () => listeners.delete(listener)
}

