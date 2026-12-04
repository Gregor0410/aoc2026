import Data.List
import Debug.Trace
colors = "roygbv"

dist :: Char -> Int -> Maybe Int
dist c i = do
    c' <- (elemIndex c colors)
    let d = ((c'-i) `mod` 6)
    return (if d==0 then 6 else d)

main :: IO()
main = do
    file <- readFile "input/2"
    let input = head $ lines file
    let output = foldl (\a b->(do
            a'<- a
            (+a')<$>(dist b a'))) (Just 0) input
    print output
