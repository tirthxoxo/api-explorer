// API Explorer shared types (TypeScript) for Open-Meteo + GitHub responses.
export interface WeatherNow { temperature_2m: number; weather_code: number; }
export interface WeatherResponse { current: WeatherNow; hourly: { temperature_2m: number[] };
  daily: { temperature_2m_max: number[]; temperature_2m_min: number[] }; }
export interface GitHubUser { login: string; avatar_url: string; public_repos: number; followers: number; following: number; }
export interface GitHubRepo { name: string; stargazers_count: number; language: string | null; html_url: string; }
export interface ProxyEnvelope<T> { cached: boolean; data: T; }
export async function fetchViaProxy<T>(path: string): Promise<T | null> {
  try { const r = await fetch("http://localhost:8001" + path, { signal: AbortSignal.timeout(3000) });
    return r.ok ? (await r.json() as ProxyEnvelope<T>).data : null; } catch { return null; } // fallback: direct API call
}
