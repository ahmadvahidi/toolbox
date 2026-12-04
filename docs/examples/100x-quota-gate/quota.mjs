// Upload quota gate, pure. One short per channel per day, one long-form per channel per week,
// and nothing uploads without a review verdict of ok.
export const CHANNELS = ['dopeak', 'algorhythm'];

export function decide(state, req) {
  const { channel, kind, review } = req;
  if (!CHANNELS.includes(channel)) throw new Error('unknown channel');
  if (kind !== 'short' && kind !== 'long') throw new Error('unknown kind');
  if (review !== 'ok') throw new Error('no reviewed build: ' + review);
  const used = state[kind][channel];
  if (used >= 1) throw new Error('quota already used for ' + kind + ' on ' + channel);
  const next = { ...state, [kind]: { ...state[kind], [channel]: used + 1 } };
  return next;
}
