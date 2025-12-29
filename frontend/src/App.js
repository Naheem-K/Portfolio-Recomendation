import { Box, Container, Heading, VStack, Button, useColorMode } from '@chakra-ui/react';
import { Routes, Route } from 'react-router-dom';
import Portfolio from './pages/Portfolio';
import Recommendations from './pages/Recommendations';
import Dashboard from './pages/Dashboard';
import Navigation from './components/Navigation';

function App() {
  const { colorMode, toggleColorMode } = useColorMode();

  return (
    <Box minH="100vh" bg={colorMode === 'light' ? 'gray.50' : 'gray.900'}>
      <Navigation />
      <Container maxW="container.xl" py={8}>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/portfolio" element={<Portfolio />} />
          <Route path="/recommendations" element={<Recommendations />} />
        </Routes>
      </Container>
    </Box>
  );
}

export default App;
