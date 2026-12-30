'use strict';
// Evenly spaced stops on fixed score (0…100) and gain (−100…100) scales.
const scoreStops = ['#f0f5f4', '#bedfd8', '#72beb4', '#258b86', '#00494c'];
const gainStops = ['#814006', '#af5d0d', '#d38a30', '#f3c67f', '#f4f4ef', ...scoreStops.slice(1)];
function scoreColor(value, mode) {
  const stops = mode === 'gain' ? gainStops : scoreStops;
  const pos = (mode === 'gain' ? value + 100 : value) / 25;
  const i = Math.min(Math.floor(pos), stops.length - 2);
  const rgb = [1, 3, 5].map(offset => {
    const channel = index => parseInt(stops[index].slice(offset, offset + 2), 16);
    return Math.round(channel(i) + (channel(i + 1) - channel(i)) * (pos - i));
  });
  return 'rgb(' + rgb.join(',') + ')';
}
