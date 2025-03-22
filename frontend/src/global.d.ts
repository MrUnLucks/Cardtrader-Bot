declare global {
  interface Card {
    name: string
    image_url: string
    id: number
    link_url: string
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

  type Language = 'en' | 'it' | 'any'
  type UserProperties = {
    price: number
    condition: Condition
    language: Language
    is_active: boolean
  }
  interface UserCard extends Card, UserProperties {}
  interface UserCards {
    [id: string]: UserCard
  }
}

export {}
