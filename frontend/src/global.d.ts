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
  interface UserCard extends Card {
    price: number
  }
  interface UserCards {
    [id: string]: UserCard
  }
}

export {}
