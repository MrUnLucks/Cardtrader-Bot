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
  type UserProperties = {
    price: number
    condition: Condition
    language: Language
  }
  interface UserCard extends Card, UserProperties {}
  interface UserCards {
    [id: string]: UserCard
  }
}

export {}
