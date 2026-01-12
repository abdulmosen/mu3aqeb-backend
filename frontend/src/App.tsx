import Activities from './components/Activities'
import Institutions from './components/Institutions'
import { useEffect, useState } from 'react'

export default function App() {
  const [filter, setFilter] = useState('')

  return (
    <div
      style={{
        minHeight: '100vh',
        background: '#1e1e1e',
        color: '#fff',
        direction: 'rtl'
      }}
    >
      <div
        style={{
          maxWidth: '900px',
          margin: '0 auto',
          padding: '40px'
        }}
      >
        <Activities
          items={[
            { id: 1, name: 'ÊÚÞíÈ ãÚÇãáÇÊ' },
            { id: 2, name: 'ÎÏãÇÊ ÅáßÊÑæäíÉ' },
            { id: 3, name: 'ÎÏãÇÊ áæÌÓÊíÉ' },
            { id: 4, name: 'ÊÌÏíÏ ÓÌá ÊÌÇÑí' },
            { id: 5, name: 'ÅÕÏÇÑ ÑÎÕÉ ÈáÏíÉ' },
            { id: 6, name: 'ÊÕäíÝ ÎÏãÇÊ' },
            { id: 7, name: 'äÔÇØ ÊÌÑíÈí' },
            { id: 8, name: 'ÎÏãÇÊ ÃÎÑì' },
            { id: 9, name: 'ÎÏãÉ ããíÒÉ' }
          ]}
          filter={filter}
          setFilter={setFilter}
        />

        <Institutions
          items={[
            { id: 1, name: 'ãÄÓÓÉ ÈÚÏ ÇáÊÚÏíá' },
            { id: 2, name: 'ãÄÓÓÉ ÇÎÊÈÇÑ' }
          ]}
        />
      </div>
    </div>
  )
}
