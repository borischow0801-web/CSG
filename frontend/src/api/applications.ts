import { http } from './http'

export async function listApplications() {
  // 占位：后端将提供 /api/applications
  const resp = await http.get('/api/applications')
  return resp.data
}

