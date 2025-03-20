declare global {
  interface Card {
    name: string
    image_url: string
    id: number
    expansion: {
      code: string
      game_id: number
      id: number
      name: string
    }
  }
  type Condition =
    | 'Near Mint'
    | 'Slightly Played'
    | 'Moderately Played'
    | 'Played'
    | 'Any Condition'

  type Language = 'En' | 'It' | 'Any'
  interface UserCard extends Card {
    price: number
    condition: Condition
    language: Language
  }
  interface UserCards {
    [id: string]: UserCard
  }
}

export {}
