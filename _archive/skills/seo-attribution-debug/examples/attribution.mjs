export function attributedChatUrl(base, landing, channel = 'bing') {
  const source = new URL(landing).searchParams;
  const target = new URL(base);
  if (source.get('fromPlatform')?.toLowerCase() !== channel) return target.href;
  const keys = ['q', 'k', 'msclkid'];
  if (!keys.some(key => source.get(key))) return target.href;
  target.searchParams.set('fromPlatform', channel);
  for (const key of keys) {
    const value = source.get(key);
    if (value) target.searchParams.set(key, value);
  }
  return target.href;
}
