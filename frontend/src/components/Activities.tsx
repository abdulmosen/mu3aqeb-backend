type Item = {
  id: number
  name: string
}

type Props = {
  items: Item[]
  filter: string
  setFilter: (v: string) => void
}

export default function Activities({ items, filter, setFilter }: Props) {
  const filtered = items.filter(i =>
    i.name.includes(filter)
  )

  return (
    <section style={{ marginBottom: '60px' }}>
      <h1 style={{ marginBottom: '20px', textAlign: 'right' }}>
        Activities
      </h1>

      <div
        style={{
          display: 'flex',
          gap: '10px',
          marginBottom: '20px'
        }}
      >
        <input
          value={filter}
          onChange={e => setFilter(e.target.value)}
          placeholder="ÇÈÍË Úä äÔÇØ"
          style={{
            flex: 1,
            padding: '10px',
            textAlign: 'right'
          }}
        />

        <button style={{ padding: '10px 18px' }}>
          ÈÍË
        </button>
      </div>

      <ul style={{ paddingRight: '20px' }}>
        {filtered.map(a => (
          <li key={a.id}>{a.name}</li>
        ))}
      </ul>
    </section>
  )
}
