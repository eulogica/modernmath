/* A plugin of mystmd (`plugins` in myst/myst.yml) that keeps its memory in bounds.

   mystmd holds every page until the last one is written, with the HTML of each formula. KaTeX
   makes this HTML by joining many short strings, and V8, the JavaScript engine of Node, keeps
   such a text as the tree of its pieces, in about three times the memory. This plugin runs on
   each page just after its formulas are rendered. It replaces the HTML of each by a copy in one
   piece, and by the same copy wherever the formula comes again, as most do. The text does not
   change, and so the site does not either.

   On 28 December 2026, with 983 pages and 399,000 formulas, 142,000 of them different, mystmd
   needed 2.4 GB with the plugin and 4.9 GB without it ("JavaScript heap out of memory"). */

const copies = new Map();

function compact(node) {
  if ((node.type === 'math' || node.type === 'inlineMath') && typeof node.html === 'string') {
    const text = Buffer.from(node.html, 'utf8').toString('utf8');   // in one piece
    if (!copies.has(text)) copies.set(text, text);
    node.html = copies.get(text);
  }
  node.children?.forEach(compact);
}

export default {
  name: 'Compact formulas',
  transforms: [{
    name: 'compact-formulas',
    doc: 'Keeps the HTML of each formula once and in one piece.',
    stage: 'document',
    plugin: () => compact,
  }],
};
