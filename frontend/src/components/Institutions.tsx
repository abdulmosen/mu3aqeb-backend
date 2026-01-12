type Item = {
  id: number
  name: string
}

export default function Institutions({ items }: { items: Item[] }) {
  return (
    <section style={{ marginTop: '40px', textAlign: 'right' }}>
      <h1 style={{ marginBottom: '20px' }}>Institutions</h1>

      <ul style={{ listStylePosition: 'inside', padding: 0 }}>
        {items.map(i => (
          <li key={i.id}>{i.name}</li>
        ))}
      </ul>
    </section>
  )
}
