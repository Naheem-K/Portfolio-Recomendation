import {
  Box,
  Flex,
  Button,
  Stack,
  Link as ChakraLink,
  useColorMode,
  Container,
  HStack,
} from '@chakra-ui/react';
import { Link as RouterLink } from 'react-router-dom';
import { MoonIcon, SunIcon } from '@chakra-ui/icons';

export default function Navigation() {
  const { colorMode, toggleColorMode } = useColorMode();

  return (
    <Box bg={colorMode === 'light' ? 'white' : 'gray.800'} boxShadow="sm">
      <Container maxW="container.xl">
        <Flex py={4} justify="space-between" align="center">
          <HStack spacing={8}>
            <ChakraLink
              as={RouterLink}
              to="/"
              fontSize="xl"
              fontWeight="bold"
              _hover={{ textDecoration: 'none' }}
            >
              Portfolio AI
            </ChakraLink>
            <HStack spacing={4} display={{ base: 'none', md: 'flex' }}>
              <ChakraLink as={RouterLink} to="/portfolio">
                Portfolio
              </ChakraLink>
              <ChakraLink as={RouterLink} to="/recommendations">
                Recommendations
              </ChakraLink>
            </HStack>
          </HStack>
          <Button onClick={toggleColorMode} variant="ghost">
            {colorMode === 'light' ? <MoonIcon /> : <SunIcon />}
          </Button>
        </Flex>
      </Container>
    </Box>
  );
}
