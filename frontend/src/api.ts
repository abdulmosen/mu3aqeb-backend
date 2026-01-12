export async function getActivities() {
  const res = await fetch('/activities/')
  return res.json()
}

export async function getInstitutions() {
  const res = await fetch('/institutions/')
  return res.json()
}
