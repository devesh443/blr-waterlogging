/** Where the sun stands, from the date and the clock in India. Good to about a degree, which is enough for shadows. */
const RAD = Math.PI / 180;
export function sun(year: number, month: number, day: number, hour: number, lat = 12.97, lon = 77.59): { up: number; east: number; north: number } {
  const n = (Date.UTC(year, month - 1, day) - Date.UTC(year, 0, 1)) / 864e5 + 1 + (hour - 5.5) / 24;
  const g = (2 * Math.PI / 365.25) * (n - 1);
  const decl = 0.006918 - 0.399912 * Math.cos(g) + 0.070257 * Math.sin(g) - 0.006758 * Math.cos(2 * g) + 0.000907 * Math.sin(2 * g);
  const late = 229.18 * (0.000075 + 0.001868 * Math.cos(g) - 0.032077 * Math.sin(g) - 0.014615 * Math.cos(2 * g) - 0.040849 * Math.sin(2 * g));
  const solar = hour * 60 + late + 4 * lon - 330; // minutes, true solar time
  const ha = (solar / 4 - 180) * RAD, la = lat * RAD;
  return {
    up: Math.sin(la) * Math.sin(decl) + Math.cos(la) * Math.cos(decl) * Math.cos(ha),
    east: -Math.cos(decl) * Math.sin(ha),
    north: Math.cos(la) * Math.sin(decl) - Math.sin(la) * Math.cos(decl) * Math.cos(ha),
  };
}
